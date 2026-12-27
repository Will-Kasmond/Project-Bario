#!/usr/bin/env python3
"""
Fetch real open GIS datasets for Bario Highlands (Kelabit Highlands, Sarawak):
  1. Elevation: AWS Open Data Terrarium tiles (SRTM / Copernicus composite)
  2. Imagery:   EOX Sentinel-2 Cloudless 2024 WMS (fallback: 2021)
  3. Vectors:   Official OpenStreetMap API v0.6 JSON (buildings, roads, river, airport, places)

Exports QGIS-ready georeferenced rasters (.tif/.tfw/.prj, .jpg/.jgw/.prj),
GeoJSON layers (including Elder-approved photogrammetry slots, generalized
sacred-site privacy polygons, and 18 illustrative access nodes), and a compact
JavaScript payload for the self-contained 3D GIS Digital Twin viewer.
"""

import base64
import io
import json
import math
import os
import struct
import urllib.request
from PIL import Image, ImageEnhance, ImageOps, ImageStat

# Bario Highlands ~10 km x 10 km bounding box (lon_min, lat_min, lon_max, lat_max)
LON_MIN, LAT_MIN, LON_MAX, LAT_MAX = 115.435, 3.695, 115.525, 3.785
ZOOM = 13

OUT_DIR = "/home/antigravity/bario_3d_gis/data"
SCRATCH_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/cd196aab-4edd-4bab-a7bd-2b0427f3178c/scratch"
UA = "BarioConnect-OpenGIS/1.0"

EPSG4326_WKT = (
    'GEOGCS["WGS 84",'
    'DATUM["WGS_1984",SPHEROID["WGS 84",6378137,298.257223563,AUTHORITY["EPSG","7030"]],'
    'AUTHORITY["EPSG","6326"]],'
    'PRIMEM["Greenwich",0,AUTHORITY["EPSG","8901"]],'
    'UNIT["degree",0.0174532925199433,AUTHORITY["EPSG","9122"]],'
    'AUTHORITY["EPSG","4326"]]'
)


def fetch_bytes(url: str, timeout: int = 25) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def deg_to_tile_f(lat: float, lon: float, z: int):
    n = 1 << z
    x = (lon + 180.0) / 360.0 * n
    lat_r = math.radians(lat)
    y = (1.0 - math.asinh(math.tan(lat_r)) / math.pi) / 2.0 * n
    return x, y


def write_world_file(path: str, width: int, height: int):
    px_x = (LON_MAX - LON_MIN) / width
    px_y = -(LAT_MAX - LAT_MIN) / height
    x0 = LON_MIN + px_x * 0.5
    y0 = LAT_MAX + px_y * 0.5
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{px_x:.12f}\n0.0\n0.0\n{px_y:.12f}\n{x0:.12f}\n{y0:.12f}\n")


def sample_dem_grid(elev_mosaic, tx0: int, ty0: int, cols: int, rows: int):
    """Bilinearly sample Web Mercator Terrarium mosaic onto a regular EPSG:4326 grid."""
    h_m = len(elev_mosaic)
    w_m = len(elev_mosaic[0])
    grid = []
    for r in range(rows):
        lat = LAT_MAX - (r / (rows - 1)) * (LAT_MAX - LAT_MIN)
        row_vals = []
        for c in range(cols):
            lon = LON_MIN + (c / (cols - 1)) * (LON_MAX - LON_MIN)
            xf, yf = deg_to_tile_f(lat, lon, ZOOM)
            px = max(0.0, min(w_m - 1.001, (xf - tx0) * 256.0))
            py = max(0.0, min(h_m - 1.001, (yf - ty0) * 256.0))
            x0, y0 = int(px), int(py)
            dx, dy = px - x0, py - y0
            v00 = elev_mosaic[y0][x0]
            v10 = elev_mosaic[y0][x0 + 1]
            v01 = elev_mosaic[y0 + 1][x0]
            v11 = elev_mosaic[y0 + 1][x0 + 1]
            v = (v00 * (1 - dx) + v10 * dx) * (1 - dy) + (v01 * (1 - dx) + v11 * dx) * dy
            row_vals.append(v)
        grid.append(row_vals)
    return grid


def sample_elev_from_grid(grid, lat: float, lon: float) -> float:
    rows = len(grid)
    cols = len(grid[0])
    fx = (lon - LON_MIN) / (LON_MAX - LON_MIN) * (cols - 1)
    fy = (LAT_MAX - lat) / (LAT_MAX - LAT_MIN) * (rows - 1)
    fx = max(0.0, min(cols - 1.001, fx))
    fy = max(0.0, min(rows - 1.001, fy))
    x0, y0 = int(fx), int(fy)
    dx, dy = fx - x0, fy - y0
    return (
        (grid[y0][x0] * (1 - dx) + grid[y0][x0 + 1] * dx) * (1 - dy)
        + (grid[y0 + 1][x0] * (1 - dx) + grid[y0 + 1][x0 + 1] * dx) * dy
    )


def in_bbox(lat: float, lon: float) -> bool:
    return LAT_MIN <= lat <= LAT_MAX and LON_MIN <= lon <= LON_MAX


def make_circle_polygon(center_lat: float, center_lon: float, rx_deg: float, ry_deg: float, n: int = 12):
    """Create a generalized, intentionally irregular regional privacy polygon."""
    ring = []
    for i in range(n):
        ang = 2.0 * math.pi * i / n
        wobble = 1.0 + 0.14 * math.sin(ang * 3.0 + 0.7) + 0.08 * math.cos(ang * 2.0)
        lat = center_lat + ry_deg * wobble * math.sin(ang)
        lon = center_lon + rx_deg * wobble * math.cos(ang)
        ring.append([round(lon, 6), round(lat, 6)])
    ring.append(ring[0])
    return ring


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(SCRATCH_DIR, exist_ok=True)

    # ------------------------------------------------------------------
    # 1. AWS Open Data Terrarium DEM (SRTM / Copernicus composite)
    # ------------------------------------------------------------------
    tx0_f, ty0_f = deg_to_tile_f(LAT_MAX, LON_MIN, ZOOM)
    tx1_f, ty1_f = deg_to_tile_f(LAT_MIN, LON_MAX, ZOOM)
    tx0, tx1 = int(tx0_f), int(tx1_f)
    ty0, ty1 = int(ty0_f), int(ty1_f)
    tiles_w = (tx1 - tx0 + 1) * 256
    tiles_h = (ty1 - ty0 + 1) * 256
    print(f"[DEM] Downloading Terrarium z={ZOOM} tiles x={tx0}..{tx1}, y={ty0}..{ty1} ({tiles_w}x{tiles_h})")

    mosaic_img = Image.new("RGB", (tiles_w, tiles_h))
    tile_count = 0
    for ty in range(ty0, ty1 + 1):
        for tx in range(tx0, tx1 + 1):
            u = f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{ZOOM}/{tx}/{ty}.png"
            raw = fetch_bytes(u)
            timg = Image.open(io.BytesIO(raw)).convert("RGB")
            mosaic_img.paste(timg, ((tx - tx0) * 256, (ty - ty0) * 256))
            tile_count += 1

    # Convert RGB Terrarium pixels to elevation in meters
    raw_px = list(mosaic_img.getdata()) if not hasattr(mosaic_img, "get_flattened_data") else list(mosaic_img.get_flattened_data())
    elev_mosaic = []
    for r in range(tiles_h):
        off = r * tiles_w
        row_e = [
            (px[0] * 256.0 + px[1] + px[2] / 256.0) - 32768.0
            for px in raw_px[off : off + tiles_w]
        ]
        elev_mosaic.append(row_e)

    # Regular EPSG:4326 grids
    dem_qgis = sample_dem_grid(elev_mosaic, tx0, ty0, 256, 256)
    dem_web = sample_dem_grid(elev_mosaic, tx0, ty0, 104, 104)

    flat_qgis = [max(0, min(65535, int(round(v)))) for row in dem_qgis for v in row]
    dem_min = min(v for row in dem_qgis for v in row)
    dem_max = max(v for row in dem_qgis for v in row)
    dem_mean = sum(v for row in dem_qgis for v in row) / (256 * 256)
    print(f"[DEM] Elevation range: {dem_min:.1f} m to {dem_max:.1f} m (mean {dem_mean:.1f} m) across {tile_count} tiles")

    # Save 16-bit TIFF + world file + PRJ for QGIS
    tif_img = Image.new("I;16", (256, 256))
    tif_img.putdata(flat_qgis)
    tif_img.save(os.path.join(OUT_DIR, "bario_dem_30m.tif"), format="TIFF")
    write_world_file(os.path.join(OUT_DIR, "bario_dem_30m.tfw"), 256, 256)
    with open(os.path.join(OUT_DIR, "bario_dem_30m.prj"), "w", encoding="utf-8") as f:
        f.write(EPSG4326_WKT)

    dem_web_flat = [round(v, 1) for row in dem_web for v in row]
    dem_json = {
        "bbox": [LON_MIN, LAT_MIN, LON_MAX, LAT_MAX],
        "cols": 104,
        "rows": 104,
        "min_m": round(dem_min, 1),
        "max_m": round(dem_max, 1),
        "mean_m": round(dem_mean, 1),
        "source": "AWS Open Data Terrarium (SRTM / Copernicus DEM composite, z=13)",
        "elev_m": dem_web_flat,
    }
    with open(os.path.join(OUT_DIR, "bario_dem_grid.json"), "w", encoding="utf-8") as f:
        json.dump(dem_json, f)

    # ------------------------------------------------------------------
    # 2. Sentinel-2 Cloudless Imagery (EOX WMS, CC-BY 4.0)
    # ------------------------------------------------------------------
    s2_layer = "s2cloudless-2024"
    s2_img = None
    for candidate in ["s2cloudless-2024", "s2cloudless-2021"]:
        u = (
            f"https://tiles.maps.eox.at/wms?SERVICE=WMS&VERSION=1.1.1&REQUEST=GetMap"
            f"&LAYERS={candidate}&SRS=EPSG:4326"
            f"&BBOX={LON_MIN},{LAT_MIN},{LON_MAX},{LAT_MAX}"
            f"&WIDTH=1024&HEIGHT=1024&FORMAT=image/jpeg"
        )
        try:
            raw = fetch_bytes(u, timeout=30)
            img = Image.open(io.BytesIO(raw)).convert("RGB")
            st = ImageStat.Stat(img)
            if max(st.stddev) > 5.0:
                s2_img = img
                s2_layer = candidate
                print(f"[S2] Downloaded {candidate} 1024x1024 ({len(raw)} bytes, mean RGB={[round(x,1) for x in st.mean]})")
                break
        except Exception as e:
            print(f"[S2] Warning: {candidate} failed: {e}")

    if s2_img is None:
        raise RuntimeError("Failed to fetch Sentinel-2 Cloudless imagery from EOX.")

    # Gentle radiometric gamma + contrast boost for readable Borneo canopy & paddy fields
    gamma = 0.68
    lut = [min(255, int(round(((i / 255.0) ** gamma) * 255.0))) for i in range(256)]
    s2_enh = s2_img.point(lut * 3)
    s2_enh = ImageEnhance.Color(s2_enh).enhance(1.18)
    s2_enh = ImageEnhance.Contrast(s2_enh).enhance(1.08)

    s2_jpg_path = os.path.join(OUT_DIR, "bario_sentinel2_cloudless.jpg")
    s2_enh.save(s2_jpg_path, format="JPEG", quality=90)
    write_world_file(os.path.join(OUT_DIR, "bario_sentinel2_cloudless.jgw"), 1024, 1024)
    with open(os.path.join(OUT_DIR, "bario_sentinel2_cloudless.prj"), "w", encoding="utf-8") as f:
        f.write(EPSG4326_WKT)

    # Compact 512x512 JPEG data URI for the self-contained browser Digital Twin
    s2_512 = s2_enh.resize((512, 512), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    s2_512.save(buf, format="JPEG", quality=80, optimize=True)
    s2_b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    print(f"[S2] Embedded 512x512 texture JPEG bytes: {len(buf.getvalue())} (base64 {len(s2_b64)})")

    # ------------------------------------------------------------------
    # 3. OpenStreetMap Footprints & Landmarks (Official OSM API v0.6)
    # ------------------------------------------------------------------
    osm_url = f"https://api.openstreetmap.org/api/0.6/map.json?bbox={LON_MIN},{LAT_MIN},{LON_MAX},{LAT_MAX}"
    print(f"[OSM] Fetching {osm_url}")
    osm_raw = fetch_bytes(osm_url, timeout=30)
    osm_data = json.loads(osm_raw.decode("utf-8"))
    elements = osm_data.get("elements", [])
    nodes = {el["id"]: (el["lat"], el["lon"]) for el in elements if el["type"] == "node"}
    print(f"[OSM] Total elements: {len(elements)}, nodes: {len(nodes)}")

    buildings_fc = {"type": "FeatureCollection", "features": []}
    network_fc = {"type": "FeatureCollection", "features": []}
    named_points = []
    village_coords = {}

    for el in elements:
        tags = el.get("tags", {})
        if el["type"] == "node" and ("place" in tags or "amenity" in tags or "tourism" in tags or "shop" in tags or "office" in tags):
            name = tags.get("name") or tags.get("name:en") or tags.get("amenity") or tags.get("tourism")
            if name and in_bbox(el["lat"], el["lon"]):
                ele_m = round(sample_elev_from_grid(dem_qgis, el["lat"], el["lon"]), 1)
                cat = "place" if "place" in tags else ("amenity" if "amenity" in tags else ("tourism" if "tourism" in tags else "service"))
                named_points.append({
                    "id": f"osm-n-{el['id']}",
                    "name": name.strip(),
                    "category": cat,
                    "subtype": tags.get("place") or tags.get("amenity") or tags.get("tourism") or tags.get("shop") or tags.get("office") or "",
                    "lat": round(el["lat"], 6),
                    "lon": round(el["lon"], 6),
                    "ele_m": ele_m,
                    "layer": "osm_landmark",
                    "consent_status": "public_osm",
                    "source": "OpenStreetMap contributors (ODbL)",
                })
                if "place" in tags:
                    village_coords[name.strip()] = (el["lat"], el["lon"], ele_m)

        elif el["type"] == "way":
            nids = el.get("nodes", [])
            coords = [nodes[nid] for nid in nids if nid in nodes]
            if len(coords) < 2:
                continue

            # Closed building footprints
            if "building" in tags and len(coords) >= 4 and nids[0] == nids[-1]:
                avg_lat = sum(c[0] for c in coords[:-1]) / (len(coords) - 1)
                avg_lon = sum(c[1] for c in coords[:-1]) / (len(coords) - 1)
                if not in_bbox(avg_lat, avg_lon):
                    continue
                ele_m = round(sample_elev_from_grid(dem_qgis, avg_lat, avg_lon), 1)
                bname = tags.get("name") or tags.get("name:en") or ""
                btype = tags.get("building", "yes")
                if "terminal" in tags.get("aeroway", "") or "school" in bname.lower() or "longhouse" in bname.lower():
                    h_m = 6.8
                elif btype in ("commercial", "public", "civic", "school", "church", "chapel"):
                    h_m = 6.0
                else:
                    h_m = 4.2
                ring = [[round(lon, 6), round(lat, 6)] for lat, lon in coords]
                buildings_fc["features"].append({
                    "type": "Feature",
                    "properties": {
                        "id": f"osm-w-{el['id']}",
                        "name": bname or f"Building ({btype})",
                        "building": btype,
                        "ele_m": ele_m,
                        "height_m": h_m,
                        "aeroway": tags.get("aeroway", ""),
                        "source": "OpenStreetMap contributors (ODbL)",
                    },
                    "geometry": {"type": "Polygon", "coordinates": [ring]},
                })

            # Airport / aeroway ways (runway, apron, aerodrome boundary)
            elif "aeroway" in tags:
                aw = tags.get("aeroway")
                if aw in ("runway", "taxiway", "apron", "aerodrome"):
                    line_3d = [[round(lon, 6), round(lat, 6), round(sample_elev_from_grid(dem_qgis, lat, lon), 1)] for lat, lon in coords]
                    network_fc["features"].append({
                        "type": "Feature",
                        "properties": {
                            "id": f"osm-w-{el['id']}",
                            "kind": "aeroway",
                            "subtype": aw,
                            "name": tags.get("name:en") or tags.get("name") or f"Bario {aw.title()}",
                            "iata": tags.get("iata", ""),
                            "icao": tags.get("icao", ""),
                            "source": "OpenStreetMap contributors (ODbL)",
                        },
                        "geometry": {"type": "LineString", "coordinates": line_3d},
                    })

            # Highways (roads & highland trails)
            elif "highway" in tags:
                line_3d = [[round(lon, 6), round(lat, 6), round(sample_elev_from_grid(dem_qgis, lat, lon), 1)] for lat, lon in coords]
                network_fc["features"].append({
                    "type": "Feature",
                    "properties": {
                        "id": f"osm-w-{el['id']}",
                        "kind": "highway",
                        "subtype": tags.get("highway", "unclassified"),
                        "name": tags.get("name:en") or tags.get("name") or "",
                        "source": "OpenStreetMap contributors (ODbL)",
                    },
                    "geometry": {"type": "LineString", "coordinates": line_3d},
                })

            # Waterways (Sungai Dappur)
            elif "waterway" in tags:
                line_3d = [[round(lon, 6), round(lat, 6), round(sample_elev_from_grid(dem_qgis, lat, lon), 1)] for lat, lon in coords]
                network_fc["features"].append({
                    "type": "Feature",
                    "properties": {
                        "id": f"osm-w-{el['id']}",
                        "kind": "waterway",
                        "subtype": tags.get("waterway", "river"),
                        "name": tags.get("name:en") or tags.get("name") or "River",
                        "source": "OpenStreetMap contributors (ODbL)",
                    },
                    "geometry": {"type": "LineString", "coordinates": line_3d},
                })

    # Extract key OSM anchor coordinates for governance slots (anchored to REAL OSM positions)
    bario_pt = village_coords.get("Bario", (3.7365, 115.4800, sample_elev_from_grid(dem_qgis, 3.7365, 115.4800)))
    labang_pt = next(
        ((p["lat"], p["lon"], p["ele_m"]) for p in named_points if "Labang" in p["name"]),
        (bario_pt[0] + 0.004, bario_pt[1] + 0.003, sample_elev_from_grid(dem_qgis, bario_pt[0] + 0.004, bario_pt[1] + 0.003)),
    )
    main_shops_pt = next(
        ((p["lat"], p["lon"], p["ele_m"]) for p in named_points if "Main Shops" in p["name"]),
        (bario_pt[0], bario_pt[1], bario_pt[2]),
    )
    paddy_lat, paddy_lon = 3.7435, 115.4695
    paddy_ele = round(sample_elev_from_grid(dem_qgis, paddy_lat, paddy_lon), 1)

    # 3 Elder-Approved Drone Photogrammetry Landmark Slots
    approved_slots = [
        {
            "id": "slot-telecentre",
            "name": "Bario Tengah Telecentre & Radio Bario Hub",
            "short_label": "Telecentre / Radio Bario",
            "landmark_type": "telecentre",
            "lat": round(main_shops_pt[0] + 0.0012, 6),
            "lon": round(main_shops_pt[1] - 0.0010, 6),
            "ele_m": round(sample_elev_from_grid(dem_qgis, main_shops_pt[0] + 0.0012, main_shops_pt[1] - 0.0010), 1),
            "layer": "approved_photogrammetry",
            "consent_status": "elder_approved",
            "consent_label": "Elder-Approved Drone Photogrammetry Slot",
            "glb_slot": True,
            "recommended_budget": "< 1.5 MB Draco .glb (LOD0 < 15k tris)",
            "note": "Primary community broadcasting & node operations anchor. Positioned near OSM 'Main Shops and Restaurants Area' pending field survey.",
        },
        {
            "id": "slot-longhouse",
            "name": "Bario / Labang Longhouse Cultural Showcase",
            "short_label": "Approved Longhouse Slot",
            "landmark_type": "longhouse",
            "lat": round(labang_pt[0], 6),
            "lon": round(labang_pt[1], 6),
            "ele_m": round(labang_pt[2], 1),
            "layer": "approved_photogrammetry",
            "consent_status": "elder_approved",
            "consent_label": "Elder-Approved Drone Photogrammetry Slot",
            "glb_slot": True,
            "recommended_budget": "< 2.0 MB Draco .glb (LOD0 < 20k tris)",
            "note": "Anchored near OSM 'Labang Longhouse Homestay'. Replace illustrative stilted longhouse mesh only after signed Cultural & Spatial Consent Agreement.",
        },
        {
            "id": "slot-paddy",
            "name": "GI-Protected Adan Highland Paddy Demo Block",
            "short_label": "Adan Paddy Block",
            "landmark_type": "paddy",
            "lat": round(paddy_lat, 6),
            "lon": round(paddy_lon, 6),
            "ele_m": paddy_ele,
            "layer": "approved_photogrammetry",
            "consent_status": "elder_approved",
            "consent_label": "Elder-Approved Drone Photogrammetry Slot",
            "glb_slot": True,
            "recommended_budget": "< 1.2 MB Draco .glb (orthomosaic patch)",
            "note": "Representative flat highland paddy basin for seasonal irrigation/harvest mapping alongside Bario smallholders (Omar et al., 2018).",
        },
    ]

    # 2 Generalized Sacred & Ecological Privacy Polygons (NO exact GPS pinpoint markers!)
    sacred_polygons = [
        {
            "id": "sacred-zone-east",
            "name": "Eastern Highland Heritage & Ancestral Ridge Zone",
            "short_label": "Protected Heritage Zone (Generalized)",
            "layer": "sacred_generalized_polygon",
            "consent_status": "restricted_polygon",
            "consent_label": "Protected — Generalized Regional Polygon (Exact GPS Suppressed)",
            "note": "Illustrative generalized ~1.2 km regional zone demonstrating spatial privacy masking for sacred/ancestral grounds and fragile highland ecosystems. Exact GPS pins and drone photogrammetry are disabled here.",
            "ring": make_circle_polygon(3.7540, 115.5055, 0.0085, 0.0072, 12),
        },
        {
            "id": "sacred-zone-north",
            "name": "Northern Forest Foraging & Ecological Buffer Zone",
            "short_label": "Ecological Buffer Zone (Generalized)",
            "layer": "sacred_generalized_polygon",
            "consent_status": "restricted_polygon",
            "consent_label": "Protected — Generalized Regional Polygon (Exact GPS Suppressed)",
            "note": "Illustrative generalized ~1.0 km buffer demonstrating non-pinpoint protection against unauthorized tourism or extraction. Drone capture prohibited without Elder authorization.",
            "ring": make_circle_polygon(3.7670, 115.4620, 0.0075, 0.0062, 12),
        },
    ]

    # 18 Proposed BarioConnect Access Nodes (clearly tagged ILLUSTRATIVE — NOT SURVEYED GPS)
    pa_ramapuh_a = village_coords.get("Pa' Ramapuh Atas", (3.729, 115.490, 1070.0))
    pa_ramapuh_b = village_coords.get("Pa' Ramapuh Bawah", (3.732, 115.487, 1068.0))
    pa_ukat = village_coords.get("Pa Ukat", (3.758, 115.486, 1075.0))
    pa_umor = village_coords.get("Pa Umor", (3.749, 115.496, 1085.0))

    raw_nodes_spec = [
        ("N01", "Bario Tengah Telecentre (Hub)", approved_slots[0]["lat"], approved_slots[0]["lon"], "Backhaul Hub"),
        ("N02", "Radio Bario Broadcast Studio", approved_slots[0]["lat"] - 0.0014, approved_slots[0]["lon"] + 0.0012, "Studio Link"),
        ("N03", "Bario Airport Terminal (WBGZ)", 3.7351, 115.4754, "Gateway Node"),
        ("N04", "Main Shops & Community Market", main_shops_pt[0], main_shops_pt[1], "Public Access"),
        ("N05", "Labang Longhouse Corridor", labang_pt[0], labang_pt[1], "Longhouse AP"),
        ("N06", "Primary School Cluster (SK Bario)", 3.7375, 115.4842, "Education AP"),
        ("N07", "Secondary School Cluster (SMK Bario)", 3.7330, 115.4852, "Education AP"),
        ("N08", "Kp Arur Layun Access Point", 3.7408, 115.4792, "Longhouse AP"),
        ("N09", "Bario Asal Valley West", 3.7448, 115.4760, "Longhouse AP"),
        ("N10", "Adan Paddy Block North", 3.7458, 115.4665, "Agri Sensor AP"),
        ("N11", "Adan Paddy Block South", 3.7370, 115.4670, "Agri Sensor AP"),
        ("N12", "Pa' Ramapuh Bawah Relay", pa_ramapuh_b[0], pa_ramapuh_b[1], "Longhouse AP"),
        ("N13", "Pa' Ramapuh Atas Relay", pa_ramapuh_a[0], pa_ramapuh_a[1], "Longhouse AP"),
        ("N14", "Pa Umor Community Node", pa_umor[0], pa_umor[1], "Longhouse AP"),
        ("N15", "Pa Ukat Community Node", pa_ukat[0], pa_ukat[1], "Longhouse AP"),
        ("N16", "Sungai Dappur Crossing Relay", 3.7485, 115.4785, "Wireless Relay"),
        ("N17", "South Valley Ridge Repeater", 3.7205, 115.4780, "Wireless Relay"),
        ("N18", "West Foothill Access Point", 3.7305, 115.4610, "Longhouse AP"),
    ]
    proposed_nodes = []
    for code, nlabel, nlat, nlon, role in raw_nodes_spec:
        proposed_nodes.append({
            "id": code,
            "name": f"{code} — {nlabel}",
            "role": role,
            "lat": round(nlat, 6),
            "lon": round(nlon, 6),
            "ele_m": round(sample_elev_from_grid(dem_qgis, nlat, nlon), 1),
            "layer": "proposed_access_node",
            "verification": "ILLUSTRATIVE — NOT SURVEYED GPS",
            "consent_status": "illustrative_pending_survey",
        })

    # Write GeoJSON outputs for QGIS / CesiumJS / Three.js
    with open(os.path.join(OUT_DIR, "bario_osm_buildings.geojson"), "w", encoding="utf-8") as f:
        json.dump(buildings_fc, f)
    with open(os.path.join(OUT_DIR, "bario_osm_network.geojson"), "w", encoding="utf-8") as f:
        json.dump(network_fc, f)

    gov_fc = {"type": "FeatureCollection", "features": []}
    for pt in named_points:
        gov_fc["features"].append({
            "type": "Feature",
            "properties": {k: v for k, v in pt.items() if k not in ("lat", "lon")},
            "geometry": {"type": "Point", "coordinates": [pt["lon"], pt["lat"], pt["ele_m"]]},
        })
    for sl in approved_slots:
        gov_fc["features"].append({
            "type": "Feature",
            "properties": {k: v for k, v in sl.items() if k not in ("lat", "lon")},
            "geometry": {"type": "Point", "coordinates": [sl["lon"], sl["lat"], sl["ele_m"]]},
        })
    for sp in sacred_polygons:
        gov_fc["features"].append({
            "type": "Feature",
            "properties": {k: v for k, v in sp.items() if k != "ring"},
            "geometry": {"type": "Polygon", "coordinates": [sp["ring"]]},
        })
    for nd in proposed_nodes:
        gov_fc["features"].append({
            "type": "Feature",
            "properties": {k: v for k, v in nd.items() if k not in ("lat", "lon")},
            "geometry": {"type": "Point", "coordinates": [nd["lon"], nd["lat"], nd["ele_m"]]},
        })
    with open(os.path.join(OUT_DIR, "bario_landmarks_and_governance.geojson"), "w", encoding="utf-8") as f:
        json.dump(gov_fc, f)

    # ------------------------------------------------------------------
    # 4. Compact JS payload for self-contained browser Digital Twin
    # ------------------------------------------------------------------
    compact_buildings = []
    for feat in buildings_fc["features"]:
        p = feat["properties"]
        ring = feat["geometry"]["coordinates"][0]
        # Quantize ring slightly to keep inline HTML lean
        compact_buildings.append({
            "id": p["id"],
            "n": p["name"],
            "b": p["building"],
            "e": p["ele_m"],
            "h": p["height_m"],
            "r": [[round(c[0], 5), round(c[1], 5)] for c in ring[:-1]],
        })

    compact_network = []
    for feat in network_fc["features"]:
        p = feat["properties"]
        coords = feat["geometry"]["coordinates"]
        # Simplify long ways gently (keep every point for short ways/runways, thin very dense trails)
        step = 1 if p["kind"] == "aeroway" or len(coords) <= 20 else 2
        pts = coords[::step]
        if coords[-1] != pts[-1]:
            pts.append(coords[-1])
        compact_network.append({
            "id": p["id"],
            "k": p["kind"],
            "s": p["subtype"],
            "n": p["name"],
            "c": [[round(c[0], 5), round(c[1], 5)] for c in pts],
        })

    payload = {
        "meta": {
            "bbox": [LON_MIN, LAT_MIN, LON_MAX, LAT_MAX],
            "center": [round((LAT_MIN + LAT_MAX) / 2, 5), round((LON_MIN + LON_MAX) / 2, 5)],
            "dem_source": f"AWS Open Data Terrarium (SRTM/Copernicus, z={ZOOM})",
            "dem_min_m": round(dem_min, 1),
            "dem_max_m": round(dem_max, 1),
            "dem_mean_m": round(dem_mean, 1),
            "s2_layer": s2_layer,
            "s2_source": f"EOX Sentinel-2 Cloudless ({s2_layer}, CC-BY 4.0)",
            "osm_source": "OpenStreetMap API v0.6 (ODbL)",
            "building_count": len(compact_buildings),
            "network_count": len(compact_network),
            "highway_count": sum(1 for x in compact_network if x["k"] == "highway"),
            "aeroway_count": sum(1 for x in compact_network if x["k"] == "aeroway"),
            "waterway_count": sum(1 for x in compact_network if x["k"] == "waterway"),
            "named_count": len(named_points),
        },
        "dem": {"cols": 104, "rows": 104, "elev": dem_web_flat},
        "s2_b64": s2_b64,
        "buildings": compact_buildings,
        "network": compact_network,
        "named_points": named_points,
        "approved_slots": approved_slots,
        "sacred_polygons": sacred_polygons,
        "proposed_nodes": proposed_nodes,
    }

    js_path = os.path.join(SCRATCH_DIR, "bario_payload.js")
    with open(js_path, "w", encoding="utf-8") as f:
        f.write("window.BARIO_DATA = ")
        json.dump(payload, f, separators=(",", ":"))
        f.write(";\n")

    print("\n=== SUMMARY ===")
    for k, v in payload["meta"].items():
        print(f"  {k}: {v}")
    print(f"  payload JS size: {os.path.getsize(js_path):,} bytes")
    print(f"  Data dir files: {sorted(os.listdir(OUT_DIR))}")


if __name__ == "__main__":
    main()

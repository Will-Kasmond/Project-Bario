# Project Bario — Complete Digital Twin, Telemetry Mockup & Stakeholder Package

## Quick Start
1. **Offline 3D & 2D Top-View GIS + Network Telemetry App (Zero Internet Required)**
   - Double-click **`Project Bario.html`** in any modern desktop or mobile browser.
   - Opens directly into the north-up **Top View (Full Bario)** (10 × 10 km Kelabit Highlands: `3.695°–3.785° N, 115.435°–115.525° E`).
   - Scroll down to the **GIS-Enabled Network Telemetry & Node Monitoring** console to inspect all 18 proposed nodes (`N01`–`N18`), simulated outage alerts, stress scenarios (`baseline`, `monsoon 32 mm/hr`, `evening peak`), the 7-source **Web-Scraped IoT & Bandwidth Reference Lookup**, and the **Provenance Schema & Anti-Spoofing Verifier**.
   - **Important**: Every telemetry figure is explicitly flagged `ILLUSTRATIVE MOCKUP — NOT A LIVE READING` (`is_live: false`) and blocked from displaying as `LIVE` until surveyed Phase 1 probes populate all 5 mandatory provenance fields.

2. **Reports & Workplan**
   - **`Project Bario - Stakeholder Analysis (Revised).pdf`** — 13-page print-ready revised report with verified APA 7th references.
   - **`Project Bario - Workplan and Findings.md`** — structured project findings, phased workplan, and actionable checklist.

3. **QGIS (`Qgis2threejs`), Three.js & CesiumJS Assets (`data/`, `threejs_app/`, `scripts/`)**
   - **`data/`** — keep named `data/` alongside `threejs_app/` so `../data/...` imports work unmodified. `bario_landmarks_and_governance.geojson` now includes `parent_id`, `connection_type`, `mockup_status`, baseline diagnostics, IoT summary, and 5-field `provenance` metadata for `N01`–`N18`.
   - **`threejs_app/index.html`** — modular Three.js `0.160.0` viewer (`OrbitControls` + `GLTFLoader`) defaulting to north-up Top View (`?view=3d` for oblique). Run `python3 -m http.server 8000` from this folder.
   - **`scripts/fetch_and_build_gis.py`** — reproducible Python extraction script.

## Key Reference Data Used for Calibration
- **KK Bario Sept 2023** (VSAT C-Band `0.5 Mbps`, `97.0%` SLA)
- **Ookla Q4 2025 Starlink Malaysia** (`98.68 Mbps` median DL, `57 ms` latency)
- **IIUM Engineering Journal (May 2025)** (LEO `99.6%` vs. GEO `94.0%` availability & tropical Ku/Ka rain fade)
- **MEASAT-3d CONNECTme NOW** (`91.5°E` GEO Ka-band HTS, `30–100 Mbps`, `>=477–600 ms` RTT)
- **SDEC MySRBN & MySRBN XL** (Nov 2025, `35,700` rural premises, `7.83 GB/day` avg. CPE traffic)
- **MCMC Determination No. 2/2023 & Ookla MY Nov 2026** (QoS floors & national medians)
- **MTSFB TR 004 (`e-PADI`), MCMC `AS923-1` (`919–923 MHz`), NICT Foliage & AgroTrack LoRa** (`97.5%` PDR, RSSI/SNR)

# Project BarioConnect: Cross-Document Analysis, Work Plan & Action List

**Source documents analyzed:**
- [Stakeholder_Analysis_(_Bario_Connect_Project_)_(LATEST0.pdf](file:///home/antigravity/upload/4025a6f4-6a71-4bd2-86e1-8079f8b6ed34/Stakeholder_Analysis_(_Bario_Connect_Project_)_(LATEST0.pdf) — UNIMAS FCSIT, *TMU 1083: Participatory AI Innovation for Sustainable Futures* (Sem 1 2026/2027, 15 pages; Lecturer: Prof. Dr. Narayanan A/L N Kulathu Ramaiyer; Due date listed: 19 November 2026).
- [BarioConnect_App_Portfolio.pptx](file:///home/antigravity/upload/4025a6f4-6a71-4bd2-86e1-8079f8b6ed34/BarioConnect_App_Portfolio.pptx) — *BarioConnect Concept Portfolio (2026–2027)*, 10 slides proposing the three-layer architecture and four-phase delivery roadmap.

---

## 1. Cross-Document Analysis (Report vs. App Portfolio)

### Executive Synthesis
Both documents converge on a compelling, community-grounded vision: transforming **Radio Bario** from a one-way community broadcast into a **low-bandwidth-first, two-way digital gateway** connecting the Bario Tengah Telecentre and Kelabit Highlands with diaspora, suppliers, schoolchildren, and global visitors.

- **Key strengths in the PDF report:** Real-world grounding via respondent insights (Yoninah Asha Premkumar, late broadcaster Sammy's legacy and January 2025 passing, smallholder struggles around GI-protected Bario Adan rice and ~60% youth outmigration), an insightful Problem Framing table rejecting a high-end 4K VR "solution in disguise" (p. 5), a clear 5-node right-to-left causal chain linking project failure to omitted maintenance stipends (p. 12), and strong ethical articulation around **Indigenous Data & Spatial Sovereignty** and four concrete second-order harms (p. 13).
- **Key strengths in the PPTX portfolio:** Disciplined product architecture (**Place Layer** / **Network Layer** / **Community Layer** across mobile web, desktop dashboard, telecentre kiosk, and broadcaster console), explicit honesty guardrails (marking the GIS map as illustrative rather than surveyed GPS data, forbidding illustrative bandwidth readings as live telemetry), offline fallback workflows when internet drops, *Trust by Design* takedown/privacy controls, and a realistic **4-phase build order** (prove connectivity before scaling 3D).

### Audit of 7 Discrepancies, Errors & Gaps Found

| # | Issue | Evidence in PDF | Alignment / Resolution in PPTX | Risk / Impact |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Team roster & attribution mismatch** | Cover page (p. 1) lists 4 members including **Dayang Nuralyaa Syaziana Binti Abang Ahmad Zaidi (115773)**, who is omitted from Section 2.1 (p. 6). Meanwhile **Shanjeev** (not on cover page; co-author on Ref #1) appears on p. 11 leading Telecentre Manager training. | Portfolio does not assign individual member names. | Academic rubric risk; unclear accountability for project roles and handover. |
| 2 | **Copy-paste corruptions in Section 3.1 Stakeholder Matrix** | On p. 7, **`Telecentre manager`** duplicates **`Telecom Provider`** values (*Interest:* "More subscribers, no reputational trouble"; *Power:* "High: owns the towers"). On p. 8, **`Elders`** carries **`Youth working in town`** values (*Impact:* "acts as remote tech support"; *Objection:* "Hidden helpers"). **`Village data reseller`** and **`Youth working in town`** appear in the matrix (p. 8) without being introduced in Section 2 (pp. 6–7). | Slide 8 restores correct separation: Elders govern cultural consent, Telecentre Manager runs operations, youth helpers need training/support. | Undermines stakeholder credibility; mischaracterizes Elder veto power and Telecentre Manager responsibilities. |
| 3 | **Incomplete Override Hierarchies & Autonomy (Section 3.2)** | Page 8 includes a solid Accountability paragraph (citing Omar et al., 2018), but *Autonomy* is a single vague sentence (*"subjected to agreement upon discussion..."*) with no explicit override hierarchy (e.g., telecom throttling, grant terms, or Elder cultural veto overriding development decisions). | Slide 8 defines clearer decision rights: community consent, provider verification, transparent data governance, named maintenance owner. | Leaves risk-without-decision-rights unresolved in practice. |
| 4 | **Terminology & typographical errors** | Page 4 expands GIS as *"Geographical Indication Sensor GIS-Enabled..."* (conflating GIS with **Geographical Indication [GI]** specialty rice). Typos include *"is is backed"* and *"digital achieve"* (p. 4), *"manages manages"* (p. 6), *"market reac"* (p. 7), *"enric hes"* and duplicate *"Global visitors"* (p. 8), *"post moterm"* (p. 12). | Portfolio uses clean terminology throughout. | Looks unedited; confuses core technical term (**GIS**) with agricultural certification (**GI**). |
| 5 | **Formatting & section numbering defects** | Page 9 is completely blank. Table of Contents (p. 2) diverges from body headings: TOC 4.1 becomes p. 10 *"4.1 Targeted Engagement Plan"*; Section 4.2.1 jumps directly to **4.3.2 Systemic Leverage Point** (p. 13); TOC 4.3 becomes **4.4** (p. 13). | Slide numbering (01–10) and section sequence are consistent. | Penalizes readability and presentation marks. |
| 6 | **Infrastructure claim tension (Fibre vs. VSAT / Vouchers)** | PDF alternates between describing an 18-node highland fibre-optic telemetry network (pp. 3–4, 6) and relying on ConnectMe vouchers (~RM12+/4GB, p. 5) or a bandwidth-limited VSAT satellite link with off-grid solar power (p. 12). | Slides 3, 5, 6 & 10 properly frame 18 nodes as *proposed*, map as *illustrative*, and require provider verification before showing live coverage. | Overstating unverified fibre telemetry risks misleading funders, lecturers, and residents. |
| 7 | **Reference & Appendix mismatches** | In-text citations `Harris (2014)` and `Tan et al. (2020)` (p. 12) are missing from Section 6.0 References (p. 14). `Khazanah Research Institute (2018)` (p. 4) is listed as `Omar, S. C., Jasmin, A. F., & Tumin, S. A. (2018)` (p. 14). Ref #1 (*Mars Walk: Planetary Surface Analysis & EVA Route-Planning System Architecture*) appears unrelated to BarioConnect. Appendix (p. 15) contains only a bare [Google Sites prototype link](https://sites.google.com/view/radio-bario-xr-highland-fibre-?usp=sharing) with no screenshots, consent forms, or survey tools. | Slide 10 includes a clear scope disclaimer distinguishing proposed design from deployed telemetry. | Weakens scholarly rigor and leaves reviewers without inspectable artifacts offline. |

---

## 2. Structured Work Plan

The plan integrates immediate document remediation (**Phase 0**) with the portfolio's **4-phase delivery roadmap** (**Phases 1–4**).

```mermaid
flowchart LR
    P0["Phase 0 (Days 1-3): Report Remediation & Alignment"] --> P1["Phase 1 (Weeks 1-3): Discover, Consent & Verify"]
    P1 --> P2["Phase 2 (Weeks 4-7): Core Connectivity & Radio MVP"]
    P2 --> P3["Phase 3 (Weeks 8-10): Lightweight 3D Twin & Archive"]
    P3 --> P4["Phase 4 (Weeks 11-12+): Pilot, Handover & Funding"]
```

### Phase 0 (Days 1–3) — Report Remediation & Portfolio Alignment
- **Goal:** Bring the Stakeholder Analysis PDF into full factual, structural, and editorial alignment with the PPTX portfolio before final submission or external sharing.
- **Key Deliverables:**
  - Corrected member attribution (Section 2.1, p. 11) and reconciled Shanjeev/Dayang roles.
  - Rebuilt Section 3.1 matrix (Telecentre Manager, Elders, Village Data Reseller, Youth Working in Town) and expanded Section 3.2 override hierarchy.
  - Fixed GIS terminology, typos, blank page 9, TOC/body numbering, and APA reference list.
  - Harmonized infrastructure wording so fibre/18-node claims match the PPTX's *proposed / pending verification* framing.
  - Enriched Appendix (UI screenshots from the Google Sites prototype, draft consent form, baseline survey draft).
- **Exit Criteria:** Zero broken references, zero copy-paste matrix errors, consistent terminology across PDF and PPTX.

### Phase 1 (Weeks 1–3) — Discover, Governance & Field Verification
- **Goal:** Validate community priorities, consent rules, and real-world network topology before writing production code.
- **Key Activities:**
  - Execute formal **Cultural & Spatial Consent Agreements** with Longhouse Leaders and Elders (defining approved sites vs. sacred/restricted areas requiring generalized polygons).
  - Run bilingual (**Kelabit/Malay**) digital literacy baseline surveys and participatory co-design sessions with residents, broadcasters, and paddy/fruit smallholders (**strictly scheduled outside peak planting/harvesting shifts**).
  - Engage the **Village Data Reseller** early to mitigate voucher-income conflict and explore transition roles (e.g., telecentre/voucher support partner).
  - Survey and verify the **18 proposed node locations**, actual backhaul/link ownership (VSAT vs. radio vs. fibre), Radio Bario streaming path, and baseline speed/latency/packet-loss measurements (logged with timestamp, location, connection type, and test method).
- **Exit Criteria:** Signed consent rules, verified node/backhaul inventory (or explicit "unverified/illustrative" tags), and baseline connectivity logs.

### Phase 2 (Weeks 4–7) — Core Connectivity & Interactive Radio MVP
- **Goal:** Prove everyday connectivity value on low-cost smartphones and weak links *before* building 3D graphics.
- **Key Activities:**
  - Build a lightweight, mobile-first web app (PWA) covering **Network Layer** and **Community Layer**:
    - 2D GIS node-status map (Leaflet/MapLibre) displaying verified/illustrative labels and data freshness timestamps.
    - Honest **bandwidth observability dashboard** (download, upload, latency, jitter, packet loss, uptime, outage log — never showing dummy readings as live data).
    - Low-bitrate **Radio Bario** live/scheduled audio player + **0/1 Knapsack heuristic broadcast scheduler** respecting local bandwidth caps.
    - Moderated **two-way community chat / voice-note inbox** and **private helpdesk** (restricted logs to prevent socioeconomic exposure).
    - Defined **local/offline fallback workflow** clearly labeling which cached resources remain available during outages.
- **Exit Criteria:** Working low-data MVP tested on throttled connections; radio stream + return channel functional; zero public exposure of household affordability data.

### Phase 3 (Weeks 8–10) — Lightweight 3D Digital Twin & Consent-Gated Heritage Archive
- **Goal:** Add the **Place Layer** as an optional progressive enhancement linked to verified GIS records.
- **Key Activities:**
  - Build a simplified, browser-based 3D Bario digital twin (no high-end VR required) covering terrain, **Bario Asal Longhouse**, highland paddy fields, and **Elder-approved** landmarks.
  - Enforce **generalized regional polygons** (never exact GPS points) for sacred grounds, ancestral graves, and fragile foraging areas.
  - Add a persistent **2D / low-detail mode toggle** for low-cost devices and weak connections.
  - Launch the consent-gated **digital archive** (oral histories, sape music, salt-making logs, GI-protected Adan rice irrigation/harvest logs) with clear attribution and takedown routes.
- **Exit Criteria:** Fast-loading 3D view with seamless 2D fallback; Elder sign-off completed on every published cultural entry and map polygon.

### Phase 4 (Weeks 11–12+) — Pilot, Handover & Sustainable Operations
- **Goal:** Break the 2–3 year abandonment causal chain (PDF p. 12) through local ownership, documentation, and recurring funding.
- **Key Activities:**
  - Run a structured pilot across residents, broadcasters, Telecentre Manager, schoolchildren (local geography/homework mode), and diaspora/global visitors.
  - Deliver hands-on, bilingual (**Malay/Kelabit**) cross-training and printed/offline SOP runbooks for the Telecentre Manager, broadcasters, and youth trainees.
  - Establish a **Radio Bario leadership continuity playbook** (preventing single-point-of-failure after Sammy's passing) and define paid micro-stipends/honoraria for youth helpers.
  - Package GIS telemetry impact briefs for fibre providers and state digital agencies (e.g., Sarawak digital agencies/SDEC or MCMC — *note: these specific agencies are examples; the PDF refers generally to "state digital agencies"*), and propose an **e-Bario eco-tourism revenue-share** allocation for ongoing maintenance.
- **Exit Criteria:** Named local maintenance owners, active SOP documentation, measured pilot KPIs (uptime, throughput/latency trend, two-way interactions, stream availability, operator readiness), and a sustainability/grant submission pack.

---

## 3. Prepared List of Things That Could Be Done (Actionable Backlog)

### Category A — Immediate Document & Rubric Fixes
- [ ] **Reconcile team roster:** Add **Dayang Nuralyaa Syaziana (115773)**'s specific role to Section 2.1 (p. 6); clarify whether **Shanjeev** (p. 11, Ref #1) is an external contributor/advisor or should be credited on the cover page.
- [ ] **Fix Section 3.1 Stakeholder Matrix (pp. 7–8):**
  - Replace duplicated `Telecom Provider` text in the **`Telecentre manager`** row (actual role: manages facility keys, daily computer timetables, node health monitoring, resident helpdesk; high operational influence, moderate/high workload impact).
  - Replace misplaced `Youth working in town` text in the **`Elders`** row (actual role: traditional authority & cultural/spatial consent; high local legitimacy; can withhold/revoke heritage and venue permissions).
  - Add **`Village data reseller`** and **`Youth working in town`** into Section 2 Stakeholder Identification so Sections 2 and 3 match 1:1.
- [ ] **Expand Section 3.2 (p. 8):** Map a clear override hierarchy showing whose decision wins during conflicts (e.g., Elder cultural veto > platform feature scope; telecom throttling/grant rules > local bandwidth ambitions; household affordability constraints > heavy UI design).
- [ ] **Fix terminology & typos:** Change *"Geographical Indication Sensor GIS-Enabled..."* (p. 4) to ***"Geographic Information System (GIS)-Enabled..."***; clean up *"is is backed"*, *"digital achieve"*, *"manages manages"*, *"market reac"*, *"enric hes"*, duplicate *"Global visitors"*, and *"post moterm"*.
- [ ] **Repair layout & numbering:** Delete blank page 9; align Table of Contents (p. 2) with body headings (4.1, 4.2, 4.2.1, **4.2.2** instead of 4.3.2, and **4.3** instead of 4.4).
- [ ] **Audit References (p. 14):** Add full entries for missing `Harris (2014)` and `Tan et al. (2020)` (cited p. 12); align `Khazanah Research Institute (2018)` (p. 4) with `Omar, Jasmin, & Tumin (2018)` (p. 14); clarify or remove Ref #1 (*Mars Walk...*) if only cited as architectural inspiration.
- [ ] **Enrich Appendix (p. 15):** Embed screenshots from the Google Sites prototype plus draft consent agreement, literacy survey questions, and an explicit illustrative-vs-verified data disclaimer matching PPTX Slides 5, 6 & 10.

### Category B — Community Governance, Ethics & Stakeholder Actions
- [ ] Draft a 1-page bilingual (**English/Malay**, with Kelabit oral walkthrough script) **Cultural & Spatial Consent Agreement** defining ownership, veto, and takedown procedures for heritage recordings and map pins.
- [ ] Write a **Geospatial Privacy Rulebook** enforcing generalized regional polygons for sacred grounds, ancestral graves, and fragile foraging sites.
- [ ] Design **private helpdesk ticket access controls** (role-based visibility so public logs never reveal household inability to afford mobile data).
- [ ] Engage the **Village Data Reseller** with a win-win transition plan (e.g., authorized support/voucher partner or kiosk service fee model rather than pure displacement).
- [ ] Design a **bilingual digital literacy & AI-marketing workshop** tailored to **Bario Ceria / Adan rice smallholders**, scheduled outside planting/harvesting peaks.
- [ ] Build a **paid youth micro-stipend / certification structure** (avoiding unpaid IT/GIS labor expectations) tied to Telecentre/eco-tourism maintenance budgets.

### Category C — Prototype & Technical Product Actions
- [ ] Upgrade beyond the static Google Sites UI mockup into a **low-bandwidth Progressive Web App (PWA)** supporting 4 modes (mobile web, desktop dashboard, telecentre kiosk, broadcaster console).
- [ ] Build a **2D GIS Node Map** (Leaflet or MapLibre) showing 18 proposed/verified nodes, backhaul links, outage alerts, and an unmistakable *"Illustrative / Unverified"* vs. *"Verified"* badge per layer.
- [ ] Implement an **Honest Bandwidth Telemetry Logger** recording `download`, `upload`, `latency`, `jitter`, `packet_loss`, `timestamp`, `location`, `connection_type`, `source`, and `confidence` (never hardcoding fake live numbers).
- [ ] Implement the **0/1 Knapsack Broadcast & Helpdesk Scheduler** as an actual working algorithm module (maximizing community reach/priority within a configurable kbps/Mbps cap, with unit tests).
- [ ] Build a **low-bitrate Radio Bario player** (e.g., 24–48 kbps Opus/AAC fallback) paired with a **moderated text/voice-note return channel** and offline submission queue.
- [ ] Add an optional **lightweight browser 3D Digital Twin** (e.g., Three.js low-poly terrain, Bario Asal Longhouse, paddy blocks) with an instant **2D / low-data mode switch** and polygon-obfuscated sacred zones.
- [ ] Create an **offline fallback state** (service worker caching schedule, emergency info, SOPs, and archived approved stories when backhaul drops).

### Category D — Operations, Capacity & Funding Actions
- [ ] Produce a **bilingual (Malay/Kelabit) Telecentre Manager SOP Runbook** covering node outage triage, solar/power checks, scheduler operation, moderation, and takedown escalation.
- [ ] Create a **Radio Bario Leadership Continuity & Backup Playbook** documenting stream credentials, station schedule handoffs, and youth announcer onboarding to mitigate post-Sammy single-point-of-failure risks.
- [ ] Assemble a **GIS Telemetry Executive Brief / Grant Deck** (KPIs + empirical usage templates) for telecom providers and state digital agencies to justify ongoing bandwidth allocation and maintenance funding (not only one-off fibre capex).
- [ ] Draft an **e-Bario Eco-Tourism Revenue-Share Proposal** routing a small slice of digital tourism / homestay / telecentre fees into recurring software maintenance and youth helper stipends.
- [ ] Define **Pilot Evaluation Metrics** matching PPTX Slide 9: node uptime %, throughput/latency trend, completed two-way interactions, Radio Bario stream availability, and local operator readiness score.

---

## 4. Copy-Ready WhatsApp Findings Summary (for `+60142190401`)

```text
*BarioConnect Analysis, Work Plan & Action List*

Hi! Here is a summary of findings from reviewing both *Stakeholder_Analysis_(_Bario_Connect_Project_)_(LATEST0.pdf* and *BarioConnect_App_Portfolio.pptx*:

*1. Overall Assessment*
Strong concept: shifting Radio Bario from one-way broadcast to a low-bandwidth, two-way digital gateway grounded in real Kelabit Highlands needs, Indigenous Data & Spatial Sovereignty, and a clear 4-phase architecture (Place / Network / Community layers). The PPTX adds crucial guardrails (illustrative vs. verified GIS/telemetry labels, offline fallback, 2D low-data toggle).

*2. Key Gaps to Fix First in the PDF Report*
- Roster mismatch: Dayang Nuralyaa Syaziana (115773) is on p.1 but missing from Sec 2.1 (p.6); Shanjeev appears on p.11 but not on p.1.
- Stakeholder Matrix copy-paste errors (pp.7-8): Telecentre Manager row duplicates Telecom Provider text; Elders row carries Youth text; Village Data Reseller & Youth in town aren't introduced in Sec 2.
- Sec 3.2 Autonomy (p.8) is too brief and lacks a clear override hierarchy.
- Terminology/typos: "Geographical Indication Sensor" instead of "Geographic Information System" (p.4), "digital achieve", "market reac", "post moterm", plus blank p.9.
- Numbering: TOC diverges from body (jumps 4.2.1 -> 4.3.2 -> 4.4).
- Claims: Align fibre/18-node claims with the PPTX's "proposed / pending verification" framing vs. VSAT/ConnectMe vouchers (~RM12+/4GB).
- References & Appendix: Add missing Harris (2014) and Tan et al. (2020); align KRI (2018) with Omar et al. (2018); clarify Ref #1 (Mars Walk); add prototype screenshots/consent templates to Appendix.

*3. Recommended 5-Phase Work Plan*
- Phase 0 (Days 1-3): Fix report errors, matrix, citations & align PDF with PPTX.
- Phase 1 (Weeks 1-3): Elder Cultural & Spatial Consent Agreements, bilingual (Kelabit/Malay) surveys outside harvest peaks, village data reseller engagement, and verify 18 node locations + baseline speeds.
- Phase 2 (Weeks 4-7): Build Core Connectivity MVP first (2D GIS map, honest timestamped telemetry, low-data Radio Bario player + 0/1 Knapsack scheduler, moderated two-way chat/voice notes, private helpdesk, offline fallback).
- Phase 3 (Weeks 8-10): Add optional lightweight 3D digital twin (with 2D toggle) and consent-gated heritage archive using generalized polygons for sacred sites.
- Phase 4 (Weeks 11-12+): Pilot with community/diaspora/schools, bilingual Telecentre SOP training, Radio Bario continuity playbook, youth stipends, e-Bario revenue-share & agency telemetry briefings.

*4. Priority Next Steps*
1) Clean up PDF matrix, roster, typos, numbering & references
2) Draft bilingual Consent Agreement + Sacred Site polygon rulebook
3) Survey/verify actual VSAT/radio/fibre nodes & log baseline speeds
4) Build low-bandwidth PWA MVP before scaling 3D features
5) Prepare Telecentre SOP runbook & sustainable stipend/grant model
```

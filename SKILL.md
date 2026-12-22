---
name: hexamatrix-core-64
description: Interact directly with the Hexa-Matrix Core-64 MCP server for high-precision hologenic/quantum profiles (TT, Meeus Ch. 47 Moon, WGS84 3D parallax, True Node), 6-bit hypercube topology, transits, synastry, multi-operator team coverage, evolution journal analytics, SVG Bio-Mandala rendering, and Bio-SciFi HTML/PDF dossiers.
---

# Hexa-Matrix Core-64 MCP Integration Skill

Use the `hexamatrix-core-64` MCP server (`hexamatrix_mcp_server.py`) whenever the user asks to compute, analyze, simulate, or export Hexa-Matrix Core-64 profiles, vortices, transits, synastry, or journal trajectories.

## Configuration Status in Antigravity IDE
- Registered globally in `~/.gemini/config/mcp_config.json` and locally in workspace `mcp_config.json` under server name `hexamatrix-core-64`.
- If newly added v2.0 tools are not yet listed in the cached MCP tool schemas, ask the user to reload MCP servers in **Additional Options (...) > MCP Servers**.

## Available MCP Tools (23)
1. **Core Hologenic & Ephemeris:**
   - `calculate_hologenetic_profile` — Full natal & 88° prenatal matrix (`canonical`, `nodes`, `polar_not`, `cosmic_26`), supports `use_true_node=True` and exposes `full_quantum_str` (`V.L.C.T.B`), `delta_t_seconds`, and `native_closed_channels`.
   - `analyze_natal_circuitry` — Internally closed harmonic channels, internal NOT axes, trigram balance, Yang bit ratio, dominant biochemical clusters, and active fuzzy cusps.
   - `get_planetary_transits` — Live positions of 13 celestial bodies with hourly `offset_hours` scrubbing.
   - `evaluate_transit_interference` — Direct ignitions, live closed channels, and NOT antipode triggers.
   - `scan_transit_windows` — Scans 1–180 days ahead for channel closures and ignitions.
   - `find_exact_vortex_ingress` — Inverse ephemeris bisection to the exact second for a body entering a target vortex/line (with retrograde detection).
2. **6-Bit Algebra, Hypercube & Biomolecular:**
   - `get_vortex_info` — Full 6-bit morphology, trigrams, NOT antipode (`DH=6`), `DH=1` neighbors, cluster, and firmware.
   - `search_vortices` — Keyword, cluster, bit-string, or trigram search.
   - `analyze_vortex_bridge` — Coupling diagnostics between two vortices.
   - `get_hypercube_topology` — Complete `DH=0..6` distribution on $Q_6$.
   - `get_amino_acid_bridge` — IUPAC amino acid, RNA codons, and codon ring partners.
3. **Thermodynamics, Synastry & Vault:**
   - `calculate_thermodynamic_yield` — $Y = (C \cdot R) / (E + \epsilon)$ and somatic prescription.
   - `analyze_network_synastry` — Dual-operator coupling and $\eta_{\text{red}}$.
   - `analyze_group_topology` — Multi-operator team collective coverage of the 64 vortices and blind spots.
   - `list_vault_profiles`, `save_vault_profile`, `delete_vault_profile` — Manage `profiles_vault.json`.
4. **Longitudinal Evolution Journal:**
   - `list_evolution_journal` — Read recent entries from `diario_evolucion_hexa_matrix.json`.
   - `append_evolution_journal` — Log a structured telemetry session + Exit-Gate action.
   - `analyze_state_trajectory` — Averages, $\Delta Y$ trend, Exit-Gate completion rate, and top vortices.
5. **Exports (Confined safely inside `exports/`):**
   - `render_biomandala_svg` — Pure vector Bio-Mandala SVG (with optional live transits).
   - `export_dossier_html` — Bio-SciFi HTML dossier with inline SVG Bio-Mandala.
   - `export_dossier_pdf` — Dark-theme ReportLab PDF dossier.

## Resources (6)
- `hexamatrix://vortices/catalog`
- `hexamatrix://channels/canonical`
- `hexamatrix://vault/profiles`
- `hexamatrix://theory/manifesto`
- `hexamatrix://journal/history`
- `hexamatrix://directives/system_prompt_v4`

## Prompts (4)
- `analyze_natal_matrix_prompt`
- `synastry_coupling_prompt`
- `thermodynamic_calibration_prompt`
- `transit_tactical_window_prompt`

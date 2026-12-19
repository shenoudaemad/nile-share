# Changelog

## v1.0.2 — 19 December 2026

- Documentation only: the README said 33 checks and the v1.0.1 entry said 36; `verify.py` runs 38. No page or model change.

## v1.0.1 — 19 December 2026

- Corrected a units error. The page said the share "drops about 22 litres a day"; 22 litres is how far the litres-per-day figure falls **over a year** at 1.73% population growth. The per-day figure is about 0.06 litres. Fixed in Arabic, English, the README and the checks.
- Made the claim precise: the constant is the 1959 agreement allocation divided by population — not what each person actually consumes, and not a measured series of water. The 1,000 and 500 m³ thresholds are now described as compared against this proxy, not as a direct scarcity measurement.
- `verify.py` now checks both numbers and fails if the old wording returns (38 checks in total).

## v1.0.0 — 19 December 2026

- First release.
- Per-person share of Egypt's 55.5 billion m³ Nile allocation, computed from the World Bank population series 1960–2025.
- Computed crossing years for the 1,000 m³ (1988) and 500 m³ (2021) water-scarcity lines.
- 1960 → 2050 chart with two model projection variants, clearly labelled as a model and not a forecast.
- Birth-year comparison and Arabic/English toggle.
- `model.py` recomputes every figure independently; `verify.py` runs 33 checks.

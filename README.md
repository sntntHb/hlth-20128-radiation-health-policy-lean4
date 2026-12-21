# HLTH-20128: Pure Lean 4 Formal Resolution of HLTH-20128: Radiation and Health Policy, ALARA Dose Reduction, Precautionary Principle, and Attenuation Ratios

[![Verify Lean 4](https://github.com/sntntHb/hlth-20128-radiation-health-policy-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20128-radiation-health-policy-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25489149.svg)](https://doi.org/10.5281/zenodo.25489149)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20128** (Dariusz Leszczynski, *"The Grand Challenge: Use of a New Approach in Developing Policies in the Area of Radiation and Health"*, *Frontiers in Public Health*, 2014, `doi:10.3389/fpubh.2014.00050`).

## Verification
```bash
lean -o RadiationHealthPolicyResolution.olean RadiationHealthPolicyResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25489149`](https://doi.org/10.5281/zenodo.25489149)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25489148`](https://doi.org/10.5281/zenodo.25489148)

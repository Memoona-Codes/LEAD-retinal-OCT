# Changelog
## v2.1.2 (25 December 2026)
- Replaced data/predictions/predictions_linear_probe.csv. The earlier file held only splits 0 and 1 and did not match the reported results. The new file holds all five splits and reproduces Table 2 (B-scan AUC 0.556 raw, 0.583 CLAHE). No reported result changed.
## v2.1.1 (21 December 2026)
- make_clahe_figure.py now writes the vector Figure 2 (letters-only panels, 174 mm, embedded fonts). No other change.
## v2.1.0 (21 December 2026)
- README aligned with the manuscript: split-restricted pools, softened claims on hyperparameters and validation data, note on shared synthetic pools in the inner folds.
- Figures 3 to 5 regenerated as vector PDFs with letters-only panel labels; added plot_label_efficiency.py.
- All tables can be recomputed from data/predictions without a GPU.
## v2.0.1 (2 November 2026)
* Code, patient-disjoint splits, prediction files and result tables for the LEAD manuscript.
* Linear-probe results use standardised features with C tuned by patient-grouped inner cross-validation (Table 2: slice AUC 0.558 raw, 0.525 CLAHE; patient AUC 0.612 raw, 0.582 CLAHE).

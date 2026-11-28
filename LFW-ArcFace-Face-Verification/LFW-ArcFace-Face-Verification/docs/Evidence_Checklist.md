# Evidence Inventory and Final Checklist — LFW Component, CSE437 Project 4

Author: Md. Sadman Al Islam Shabab (ID 0242310005101104)

## 1. Evidence inventory (section -> source)

| Report section | Primary source |
|---|---|
| III.A, Table I (dataset) | `lfw_view2_pairs.csv`, `lfw_image_manifest.csv`, notebook cells 49-55 |
| III.C open-set split | notebook cell 91; `lfw_open_set_gallery/known_probes/unknown_validation/unknown_test.csv` |
| III.D attributes | `lfw_attribute_analysis.csv`, `lfw_attribute_pair_details.csv`, `lfw_matched_attributes.csv` |
| III.E, VI.C detectors | `lfw_detector_comparison.csv`, notebook cells 78, 105 |
| III.F environment | notebook cells 42, 49, 64, 69, 77, 112 |
| IV.A face selection | notebook cells 80-82 (final), cell 52 (earlier run) |
| IV.D thresholds | notebook cell 83; `lfw_10fold_results.csv` |
| VI.A Tables III-IV, Figs 3-5 | `lfw_10fold_oof_predictions.csv`, `lfw_10fold_results.csv` |
| VI.B Table V, Fig 6 | `lfw_open_set_known_scores.csv`, `..._unknown_test_scores.csv`, `lfw_open_set_threshold.csv` |
| VI.D Table VII, Fig 8 | `lfw_detector_latency_measurements.csv`, `..._summary.csv`, notebook cell 107 |
| VII.A Table VIII, Fig 9 | `lfw_alignment_ablation_summary/folds/predictions.csv` |
| VIII Tables X-XI, XIII, Figs 11-12 | `lfw_failure_case_candidates.csv`, `lfw_failure_inspection_sheet.png`, OOF predictions + detector log |
| IX Table XII, Fig 13 | `Screenshot (21/22/23).png`, `lfw_demo_config.json`, notebook cell 112 |

Dashboard `LFW_Complete_Results_Dashboard.csv` was used only as a cross-check.

## 2. Independent verification (recomputed from raw CSVs)

All headline numbers reproduced exactly: accuracy 96.83%, precision 98.82%, TAR 94.80%, F1 96.77%, AUC 0.9789, OOF FAR 1.13%, TAR@FAR<=1% 94.77%, confusion matrix 2844/2966/34/156; ablation (both arms); open-set (2,041 / 20 / 367 / 12 of 1,596; DIR 84.06%, rank-1 94.19%, acceptance 84.88%); detectors (7,642 / 59 / 598 / 1,542; overlap 7,642/0/59/0); latency (1,000 obs each; means, medians, P95, FPS); attribute accuracies; zero identity overlap in open-set groups.

## 3. Discrepancies and findings that you should know about

1. **Fold SD 0.64 pp is the population SD (ddof=0).** The sample SD is 0.68 pp. The paper states both.
2. **Two different pipelines exist in the notebook.** Cell 52/56 (earlier) embeds the highest-confidence face and gives 98.18% accuracy / AUC 0.9846 / TAR@FAR<=1% 96.53% (accuracy-maximising thresholds, no saved artefacts). Cells 80-83 (final, `arcface_checkpoint.pkl`) embed the largest face and give your reported 96.83% / 0.9789. The paper reports the final run as primary and discloses the earlier run in Section X.
3. **Open-set protocol differs from the course specification.** The spec enrols every identity with >=2 images; the notebook uses a 70/15/15 identity split on the 7,701-image subset. Disclosed in III.C and X.
4. **SCRFD 100% coverage depends on 11 fallback detections** (thresholds 0.3/0.2/0.1; lowest confidence 0.19). Disclosed.
5. **Failure candidates are not random:** first 10 per group in alphabetical order; 3 images appear in two groups (27 unique).
6. **New diagnostic (added by me, from your CSVs):** 151 of 156 false negatives involve an image with >1 SCRFD face (vs 35.5% of all pairs). Single-face pairs: 99.12% accuracy. Labelled in the paper as post-hoc, not an official result.
7. Paired exact McNemar test on alignment ablation: 36 vs 31 discordant pairs, p = 0.63 (computed by me).

## 4. Targets not met (stated in the paper)

A1 accuracy >=99.0% and TAR>=97% at FAR=1%: **not met** (96.83%, 94.77%). A2 DIR>=90% at 1% FPIR: **not met** (84.06% at 0.75%). A6 full pipeline >=10 FPS: **not measured**; SCRFD alone is 4.49 FPS. A5 attribute gap >3 pp: no gap exceeded 3 pp (max 2.30).

## 5. Items still needed from you

- **No-face and multiple-face Gradio screenshots** (you described four; only three were supplied). The paper says these branches exist in code and that screenshots are not shown. Capture them and add as a Fig. 13(d,e) if you want them included.
- **University name** (placeholder in the author block). Your phone number was deliberately left out of the paper.
- **CPU model/cores** for the latency benchmark (not recorded in the notebook, so not reported).
- Optional: re-run with centre/largest-vs-confidence face selection to test the exploratory result (Future Work).

## 6. Reference verification

Checked online this session: LFW tech report 07-49; LFW updates report UM-CS-2014-003; ArcFace (DOI 10.1109/CVPR.2019.00482; the publisher record gives pp. 4685-4694 whereas the CVF open-access copy lists 4690-4699, so rely on the DOI); SCRFD (ICLR 2022, arXiv 2105.04714); Günther et al. open-set (CVPRW 2017, pp. 573-582, authors Günther, Cruz, Rudd, Boult); Kumar et al. ICCV 2009 pp. 365-372.
Included from standard bibliographic knowledge and **not re-checked online** — please confirm DOIs/pages before submission: Viola-Jones 2001, Lienhart-Maydt 2002, Scheirer et al. TPAMI 2013, Zhang et al. MTCNN 2016, Umeyama 1991, Bradski 2000, Abid et al. Gradio 2019, InsightFace GitHub entry.

## 7. File notes

- `IEEE_LFW_Report.docx`: editable, native Word equations, two-column IEEE layout (US Letter, Times New Roman 10 pt). Passed schema validation. Not opened in desktop Word here.
- `IEEE_LFW_Report.pdf`: 11 pages. The PDF renderer used here cannot draw native Word equations, so the PDF uses high-resolution equation images; content is identical.
- Fig. 2 is a labelled schematic (template coordinates), not an experimental output. All other figures are generated from your CSVs or are crops of your real outputs (Fig. 12 from your inspection sheet, Fig. 13 from your screenshots).
- I used the official IEEE conference layout conventions manually; it is not the IEEE Word template file itself. If your instructor requires the template file, paste the content into it.

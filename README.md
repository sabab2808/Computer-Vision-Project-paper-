<div align="center">

<img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/assets/banner.png" alt="Face Verification and Open-Set Identification on LFW" width="100%">

<br>

# Face Verification & Open-Set Identification on LFW

### ArcFace embeddings · SCRFD detection · five-point alignment · cosine similarity

<br>

[<img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/assets/badges/paper.png" alt="Paper" height="34">](LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/paper/IEEE_LFW_Report.pdf)
[<img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/assets/badges/demo.png" alt="Demo" height="34">](LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/demo/app.py)
[<img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/assets/badges/notebook.png" alt="Notebook" height="34">](LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/notebook/computervision.ipynb)

<p align="center">
<img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/assets/badges/python.png" alt="python" height="22">
<img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/assets/badges/insightface.png" alt="insightface" height="22">
<img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/assets/badges/onnx.png" alt="onnx" height="22">
<img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/assets/badges/opencv.png" alt="opencv" height="22">
<img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/assets/badges/dataset.png" alt="dataset" height="22">
<img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/assets/badges/license.png" alt="license" height="22">
<img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/assets/badges/course.png" alt="course" height="22">
</p>

<sub>**CSE437 Computer Vision · Project 4 · LFW component**</sub>

<br>

**[✨ Overview](#overview) · [📊 Results](#results) · [🎯 Scorecard](#scorecard) · [🖥️ Demo](#demo) · [🗂️ Structure](#structure) · [🔁 Reproduce](#reproduce) · [⚠️ Limitations](#limitations)**

</div>

<br>

> [!IMPORTANT]
> **Scope.** This repository covers the **LFW component only**. The presentation-attack (spoof-detection) components of the course project use other datasets and are **neither included nor claimed** here.

---

## 📑 Table of contents

<table>
<tr>
<td valign="top">

**Understand**
- [✨ Overview](#overview)
- [🧭 Pipeline](#pipeline)
- [🏆 At a glance](#glance)

</td>
<td valign="top">

**Evaluate**
- [📊 Results](#results)
- [🎯 Course target scorecard](#scorecard)
- [🔬 Key diagnostic finding](#diagnostic)

</td>
<td valign="top">

**Use**
- [🖥️ Run the demo](#demo)
- [🗂️ Repository structure](#structure)
- [🔁 Reproduce](#reproduce)

</td>
<td valign="top">

**Trust**
- [⚠️ Honest limitations](#limitations)
- [🧾 Evidence & integrity](#evidence)
- [📚 References & cite](#references)

</td>
</tr>
</table>

---

<a id="overview"></a>

## ✨ Overview

A face-verification system assembled **entirely from pretrained components** (no training or fine-tuning) and evaluated with care for leakage, operating points and failure modes.

| | Stage | Component |
|:--:|---|---|
| 🔍 | **Detection** | OpenCV **Haar cascade** (baseline) vs. InsightFace **SCRFD** |
| 📐 | **Alignment** | **Five-point** landmark similarity transform → 112×112 template |
| 🧬 | **Embedding** | InsightFace **buffalo_l** (ArcFace family) → 512-d, L2-normalised |
| ⚖️ | **Matching** | **Cosine similarity** with a threshold calibrated on *other* folds only |
| 🧪 | **Evaluation** | Official **LFW View 2** (10-fold) · alignment ablation · **open-set** identification · attribute slices · detector latency · failure analysis |
| 🖥️ | **Demo** | Interactive **Gradio** app → `MATCH` / `NO MATCH` |

<a id="pipeline"></a>

## 🧭 Pipeline

```mermaid
flowchart LR
    A([🖼️ Input image]) --> B[🔍 SCRFD<br/>detection]
    B --> C[☝️ Face selection<br/>largest bbox]
    C --> D[📐 5-point<br/>alignment 112×112]
    D --> E[🧬 ArcFace<br/>512-d embedding]
    E --> F[📏 L2 norm]
    F --> G{{⚖️ Cosine similarity}}
    G -->|"s ≥ τ (10-fold)"| H([✅ MATCH])
    G -->|"s < τ"| I([❌ NO MATCH])
    G -.->|"max over gallery ≥ τ_os"| J([🔓 Open-set identity])
    style H fill:#d4f4dd,stroke:#2e7d32,color:#111
    style I fill:#fde0e0,stroke:#c62828,color:#111
    style J fill:#e3f0ff,stroke:#1565c0,color:#111
```

<details>
<summary><b>🖼️ Static pipeline figure (used in the paper)</b></summary>
<p align="center"><img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/figures/fig01_architecture.png" width="46%" alt="Pipeline architecture"></p>
</details>

---

<a id="glance"></a>

## 🏆 At a glance

<table>
<tr>
<td align="center" width="25%"><h3>96.83%</h3>LFW View 2<br>accuracy<br><sub>10-fold, leakage-free</sub></td>
<td align="center" width="25%"><h3>0.9789</h3>ROC-AUC<br><br><sub>pooled out-of-fold</sub></td>
<td align="center" width="25%"><h3>84.06%</h3>Open-set DIR<br><br><sub>at 0.75% FPIR</sub></td>
<td align="center" width="25%"><h3>10×</h3>SCRFD vs Haar<br>CPU latency<br><sub>222.5 ms vs 21.6 ms</sub></td>
</tr>
</table>

---

<a id="results"></a>

## 📊 Results

### 1️⃣ Official LFW View 2 verification

*6,000 pairs · 10 folds · each fold's threshold calibrated on the other nine (training FAR ≤ 1%)*

| Accuracy | Precision | Recall / TAR | F1 | ROC-AUC | OOF FAR | TAR @ FAR ≤ 1% |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| **96.83%** | 98.82% | 94.80% | 96.77% | **0.9789** | 1.13% | 94.77% |

**Confusion matrix:** TP 2,844 · TN 2,966 · FP 34 · FN 156 &nbsp;|&nbsp; **Fold accuracy:** mean 96.83%, SD 0.64 pp (population; sample SD 0.68 pp)

> [!NOTE]
> **OOF FAR** (1.13%, fold-specific thresholds) and **TAR @ FAR ≤ 1%** (a point on the single pooled ROC curve) are **different measurements** and are not interchangeable.

<table>
<tr>
<td align="center"><img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/figures/fig03_similarity_distribution.png" width="100%"><br><sub><b>Genuine vs impostor similarity</b></sub></td>
<td align="center"><img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/figures/fig04_roc.png" width="100%"><br><sub><b>ROC curve (log FAR axis)</b></sub></td>
<td align="center"><img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/figures/fig05_confusion_matrix.png" width="100%"><br><sub><b>Confusion matrix</b></sub></td>
</tr>
</table>

### 2️⃣ Open-set identification

*Custom identity-disjoint protocol · seed 42 · threshold 0.560949 calibrated on unknown **validation** data only*

| Enrolled IDs | Known probes | Unknown val / test |
|:--:|:--:|:--:|
| 1,091 | 2,428 | 1,594 / 1,596 |

| Rank-1 (before rejection) | Known acceptance | **DIR** | Unknown FPIR | Unknown rejection |
|:--:|:--:|:--:|:--:|:--:|
| 94.19% | 84.88% | **84.06%** (2,041 / 2,428) | 0.75% (12 / 1,596) | 99.25% |

<p align="center"><img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/figures/fig07_open_set.png" width="48%" alt="Open-set results"></p>

> [!NOTE]
> Rank-1 accuracy ignores the rejection threshold; **DIR** additionally requires acceptance. This protocol is **custom**, not official LFW View 2.

### 3️⃣ Further experiments

<details open>
<summary><b>📐 Alignment ablation</b> — alignment helps only marginally</summary>
<br>

| Variant | Accuracy | TAR | ROC-AUC | OOF FAR | FP / FN |
|---|:--:|:--:|:--:|:--:|:--:|
| Five-point aligned | 96.83% | 94.80% | 0.9789 | 1.13% | 34 / 156 |
| Padded square crop (×1.25) | 96.75% | 94.53% | 0.9778 | 1.03% | 31 / 164 |

**+0.08 pp** accuracy for alignment; a paired exact test on discordant pairs gives *p* = 0.63 (not statistically distinguishable).

<p align="center"><img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/figures/fig06_alignment_ablation.png" width="42%"></p>
</details>

<details>
<summary><b>👓 Attribute-wise evaluation</b> — no subgroup gap above 3 pp</summary>
<br>

| Attribute | Both present | Both absent | Mixed |
|---|:--:|:--:|:--:|
| Eyeglasses | 96.71% | 96.38% | 98.55% |
| Wearing hat | 98.64% | 96.33% | 98.13% |
| Harsh lighting | 97.81% | 95.90% | 97.59% |

Categories are an **operational threshold** on classifier scores (score > 0 = present), *not* manually verified ground truth. Differences are described, not explained causally.

<p align="center"><img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/figures/fig08_attributes.png" width="42%"></p>
</details>

<details>
<summary><b>⚡ Detector comparison & latency</b> — coverage vs. speed</summary>
<br>

*7,701 images · CPU · detector-only benchmark (1,000 measurements per detector)*

| Detector | Coverage | Multi-detection images | Mean | Median | P95 | FPS |
|---|:--:|:--:|:--:|:--:|:--:|:--:|
| Haar cascade | 99.23% (59 missed) | 598 | 21.6 ms | 21.3 ms | 28.3 ms | 46.3 |
| SCRFD (ONNX, CPU) | 100%* | 1,542 | 222.5 ms | 191.6 ms | 294.5 ms | 4.5 |

\* includes 11 images recovered only by lowering the SCRFD threshold (0.3 / 0.2 / 0.1). Multiple detections are **not** automatically errors: most inspected cases show several real people.

<table><tr>
<td align="center"><img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/figures/fig09_detector_comparison.png" width="100%"></td>
<td align="center"><img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/figures/fig10_latency.png" width="100%"></td>
</tr></table>
</details>

<details>
<summary><b>🧩 Failure-case examples</b> — visually inspected detector candidates</summary>
<br>

30 candidates (10 Haar misses, 10 Haar multi-detections, 10 SCRFD multi-detections) were inspected: all 10 Haar misses are **true misses** of a visible face; most multi-detection images contain **several genuine people**; 3 Haar extras look like probable duplicates (unconfirmed, no boxes drawn).

<p align="center"><img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/figures/fig12_failure_examples.png" width="46%"></p>
</details>

---

<a id="scorecard"></a>

## 🎯 Course target scorecard

| | Target | Required | Achieved | Status |
|:--:|---|:--:|:--:|:--:|
| A1 | LFW verification accuracy | ≥ 99.0% | 96.83% | ❌ **not met** |
| A1 | TAR at FAR = 1% | ≥ 97% | 94.77% | ❌ **not met** |
| A2 | Open-set DIR at 1% FPIR | ≥ 90% | 84.06% (at 0.75% FPIR) | ❌ **not met** |
| A5 | Attribute accuracy gap | analyse if > 3 pp | max gap 2.30 pp | ✅ none exceeded |
| A6 | Full-pipeline speed | ≥ 10 FPS | not measured · SCRFD alone = 4.49 FPS | ⚠️ **not demonstrated** |

<a id="diagnostic"></a>

## 🔬 Key diagnostic finding

> [!TIP]
> **Face selection, not the embedding network, is the main error source.**
> **151 of the 156 false rejections** involve an image where SCRFD found **more than one face**, although such pairs are only 35.5% of all pairs. On pairs where both images contain a single detected face, accuracy is **99.12%**.
> *This is a post-hoc diagnostic, not an official benchmark result.*

<table>
<tr>
<td width="42%"><img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/figures/fig11_face_count_diagnostic.png" width="100%"></td>
<td valign="top">

| Subset | Pairs | Accuracy | TAR |
|---|:--:|:--:|:--:|
| Both images: one face | 3,869 | 99.12% | 99.74% |
| ≥ 1 image: multi-face | 2,131 | 92.68% | 85.87% |

An earlier exploratory run (highest-confidence face instead of largest face) printed AUC 0.9846 vs. the final 0.9789, which supports the same conclusion.

</td>
</tr>
</table>

---

<a id="demo"></a>

## 🖥️ Run the demo

```bash
git clone https://github.com/<your-username>/LFW-ArcFace-Face-Verification.git
cd LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification
pip install -r requirements.txt
python demo/app.py        # local Gradio app · buffalo_l weights download on first run
```

| ✅ Behaviour | Detail |
|---|---|
| Inputs | Two image panels · **Verify Faces** button |
| Guards | Rejects images with **no face** or **more than one face** |
| Output | `MATCH` / `NO MATCH`, cosine similarity, threshold, per-image detection status |
| Threshold | **0.142422** = median of the 10 fold thresholds |

<p align="center"><img src="LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/figures/fig13_gradio_demo.png" width="55%" alt="Gradio demo outputs"></p>

> [!WARNING]
> The demo threshold is a practical value derived from cross-validation, **not** an independently validated deployment threshold. The demo is a **proof of concept and not production-ready**: no liveness / anti-spoofing, no demographic evaluation.

---

<a id="structure"></a>

## 🗂️ Repository structure

```text
LFW-ArcFace-Face-Verification/
├── 📄 paper/            IEEE-style report (PDF + editable DOCX)
├── 🖼️ figures/          13 figures used in the paper (Fig. 2 is a schematic)
├── 📈 results/          raw experiment outputs: OOF predictions, open-set scores, latency, failure candidates (CSV/JSON)
├── 📓 notebook/         Kaggle notebook with the full experiments
├── 🖥️ demo/             standalone Gradio app, demo config, real screenshots
├── 🛠️ paper_build/      scripts that regenerate figures and the DOCX/PDF
├── 🧾 docs/             evidence inventory & verification checklist
├── 🎨 assets/           README banner
├── 📦 requirements.txt
└── ⚖️ LICENSE
```

<a id="reproduce"></a>

## 🔁 Reproduce

| 🎯 Goal | 🔧 How |
|---|---|
| **Re-run the experiments** | Open `notebook/computervision.ipynb` on Kaggle with the LFW images and attribute file (**not included**). Final embeddings were cached in `arcface_checkpoint.pkl` (not committed). The notebook also holds out-of-scope CelebA-Spoof cells. |
| **Check any number** | Every paper metric is traceable to a file in [`results/`](LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/results/) — see [`docs/Evidence_Checklist.md`](LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/docs/Evidence_Checklist.md). |
| **Rebuild figures & paper** | [`paper_build/README.md`](LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/paper_build/README.md) |

<details>
<summary><b>🛠️ Environment used (as recorded in the notebook)</b></summary>
<br>

| Component | Value |
|---|---|
| Platform | Kaggle notebook |
| Python / PyTorch | 3.13.16 / 2.11.0+cu130 |
| ONNX Runtime | 1.32.0 — **CPUExecutionProvider** (no GPU used for detection/embedding) |
| InsightFace / Gradio | 2.1 (buffalo_l) / 6.30.0 |
| CPU model | not recorded |
| Seed | 42 |

</details>

---

<a id="limitations"></a>

## ⚠️ Honest limitations

<details>
<summary><b>Click to expand the full list</b></summary>
<br>

- ❌ **Targets not met:** 99% accuracy, 97% TAR@FAR=1%, 90% open-set DIR; full-pipeline 10 FPS **not measured**.
- 🔀 **Two pipelines in the notebook:** an earlier exploratory run (highest-confidence face, accuracy-maximising thresholds) printed 98.18% / AUC 0.9846; the final run (largest face, FAR ≤ 1% thresholds) gives 96.83% / 0.9789. **Every reported number comes from the final run.**
- 🧪 **Open-set protocol** is custom (70/15/15 identity split on the 7,701-image subset, single seed) and differs from the course specification and from prior open-set LFW protocols.
- 🏷️ **Attribute categories** are thresholded classifier scores, not human labels.
- 🔎 **Failure candidates** are the first ten per category in alphabetical order, with no bounding boxes drawn.
- ⏱️ **Latency** is detector-only, on a CPU whose model was not recorded; SCRFD was **not** GPU-accelerated.
- 🧬 Pretrained-model training data were **not audited** for identity overlap with LFW; **fairness** was not evaluated.

</details>

<a id="evidence"></a>

## 🧾 Evidence & integrity

- All headline numbers were **recomputed from the raw CSVs** and match the notebook outputs.
- The consolidated dashboard CSV was used only as a cross-check; it does not override the original records.
- A full source-to-section mapping and a list of open items is in [`docs/Evidence_Checklist.md`](LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/docs/Evidence_Checklist.md).

## 🗺️ Roadmap

- [x] Leakage-free 10-fold LFW View 2 evaluation
- [x] Alignment ablation, attribute slices, detector latency, failure analysis
- [x] Open-set identification (custom protocol)
- [x] Gradio demo and IEEE-style report
- [ ] Re-run with confidence / centrality-based face selection and compare
- [ ] Draw boxes and inspect the false-negative pairs
- [ ] Multi-seed open-set evaluation with the full gallery from the specification
- [ ] Time the complete pipeline on documented hardware
- [ ] Fairness evaluation across demographic groups
- [ ] Add screenshots of the no-face and multiple-face demo errors

---

<a id="references"></a>

## 📚 References & cite

<details>
<summary><b>Key references</b></summary>
<br>

1. G. B. Huang *et al.*, “Labeled Faces in the Wild,” UMass Amherst Tech. Rep. 07-49, 2007.
2. G. B. Huang and E. Learned-Miller, “LFW: Updates and new reporting procedures,” UM-CS-2014-003, 2014.
3. J. Deng *et al.*, “ArcFace: Additive angular margin loss for deep face recognition,” CVPR 2019, doi:10.1109/CVPR.2019.00482.
4. J. Guo *et al.*, “Sample and computation redistribution for efficient face detection (SCRFD),” ICLR 2022.
5. M. Günther *et al.*, “Toward open-set face recognition,” CVPRW 2017, doi:10.1109/CVPRW.2017.85.
6. N. Kumar *et al.*, “Attribute and simile classifiers for face verification,” ICCV 2009.
7. P. Viola and M. Jones, “Rapid object detection using a boosted cascade of simple features,” CVPR 2001.

The complete, numbered list is in the paper.

</details>

```bibtex
@techreport{shabab2026lfw,
  title  = {Face Verification and Open-Set Identification Using ArcFace-Based Deep Face Representations on the Labeled Faces in the Wild Dataset},
  author = {Shabab, Md. Sadman Al Islam},
  year   = {2026},
  note   = {CSE437 Computer Vision, Project 4 (LFW component)}
}
```

## 👤 Author

<div align="center">

**Md. Sadman Al Islam Shabab**
📧 [shabab23105101104@diu.edu.bd](mailto:shabab23105101104@diu.edu.bd)

</div>

## ⚖️ License & data notice

Code and report are released under the [MIT License](LFW-ArcFace-Face-Verification/LFW-ArcFace-Face-Verification/LICENSE). The **LFW** dataset, **InsightFace buffalo_l** weights and the LFW attribute file have their own terms and are **not** redistributed here. The screenshots in `demo/screenshots/` show photographs of real people used as test inputs — remove them before publishing if you do not have the right to share them.

<div align="center">
<br>

⭐ *If you find this useful, consider starring the repository.* ⭐

</div>

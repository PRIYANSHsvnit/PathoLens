# PathoLens
### Deep Learning for Disease Detection and Localization in Medical Images

Final Year Project. We are building a deep learning system that does three things with medical images:

| Task | Question it answers | Typical output |
|---|---|---|
| **Classification** | *Is there a disease, and which one?* | Class label + confidence |
| **Segmentation** | *Where exactly is the affected region?* | Pixel-level mask |
| **Anomaly Detection** | *Does this image look abnormal compared to healthy ones?* | Anomaly score + heatmap |

Architectures we are exploring: **CNNs, U-Net-style segmentation networks, Vision Transformers (ViT), hybrid CNN-Transformers**, and **explainability (Grad-CAM)**.

Target domain: **thoracic X-rays**. We prefer veterinary data (dogs/cats), in line with the SVNIT veterinary imaging research. If no suitable public vet dataset with labels/masks turns up, we fall back to human chest X-ray datasets.

---

## Repository structure

```
FYP/
├── AGENTS.md                    # Context for AI assistants (Codex/Claude); read first
├── docs/
│   ├── PROGRESS.md              # Current status, decisions, findings, experiments
│   ├── kaggle-workflow.md       # How to run code on Kaggle
│   ├── learning-roadmap.md      # Concepts each member must understand
│   ├── candidate-papers.md      # Shortlist of papers to screen
│   ├── datasets.md              # Dataset candidates and the final decision
│   └── papers/
│       ├── TEMPLATE.md          # 10-point analysis template (copy per paper)
│       └── comparison.md        # Side-by-side comparison of the final 5 papers
├── notebooks/                   # Exploration and training notebooks (Kaggle/Colab)
├── src/                         # Reusable code (dataset, models, training, metrics)
├── scripts/                     # Utility scripts
├── requirements.txt
└── README.md
```

Not tracked in git (see `.gitignore`): paper PDFs (`files/`), datasets (`data/`), model checkpoints and secrets such as `kaggle.json`. Papers live in the shared Google Drive.

---

## Compute

Train on **Kaggle Notebooks** (free T4/P100 GPU, about 30 h/week) or **Google Colab**. Use local machines for writing and debugging code on small batches.

Check your environment with:
```
python scripts/check_env.py
```

---

## Plan for this month

| Week | Focus | Deliverable |
|---|---|---|
| 1 | Concepts + paper screening + dataset search | ~10 candidate papers screened, **dataset decision** |
| 2 | Deep analysis of 5 papers | Filled-in `docs/papers/*.md` + `comparison.md`, **baseline paper chosen** |
| 3 | Baseline implementation | Data pipeline, training run, first metrics |
| 4 | Evaluation + explainability + presentation | Results vs. paper, Grad-CAM visuals, slides |

### How we choose the baseline paper
We do not just pick the highest accuracy. We weigh: relevance to our three tasks, whether the dataset is available, whether the code is public, reproducibility, model complexity, and whether it can train on a free GPU within a few hours.

---

## Team

| Member | Primary area |
|---|---|
| _TBD_ | Classification |
| _TBD_ | Segmentation |
| _TBD_ | Anomaly detection |
| _TBD_ | Data pipeline & evaluation |

Everyone reads at least one paper in depth and must be able to explain the full pipeline.

## Workflow
- Work on a branch, then open a PR into `main`. Keep commits small and descriptive.
- Notebooks: clear outputs before committing unless the outputs are results we want to keep.
- Every piece of code (including LLM-assisted code) must be understood by the person committing it.

# AGENTS.md: Context for AI coding assistants (Codex, Claude Code, etc.)

**Read this file first, then `docs/PROGRESS.md`.** Together they hold the full project state.

## Project
**PathoLens: Deep Learning for Disease Detection and Localization in Medical Images.**
Final Year Project (team of students, SVNIT-affiliated supervisor). There are three assigned tasks:
1. **Classification**: normal vs. diseased / disease type
2. **Segmentation**: locate the affected region (mask)
3. **Anomaly detection**: flag abnormal images and regions, trained on normal data

Architectures in scope: CNNs, U-Net-family, Vision Transformers, hybrid CNN-Transformers, Grad-CAM for explainability.
Preferred domain: **dog/cat thoracic X-rays** (aligned with PhD scholar Krunal Patel's research on veterinary thoracic and musculoskeletal disease). The fallback is human chest X-ray if no suitable vet data is found.

### Month-1 goal (initialization phase)
Learn the concepts, then screen papers and deeply analyse 5 of them. Choose 1 as the baseline reference, choose a dataset, implement and train the **baseline model**, compare its results against the paper, and present.

The supervisor's rule is that LLM-written code is allowed, **but the team must understand every line**. So keep code simple, readable and well commented. Explain *why*, not just *what*. Don't over-abstract.

## Where things live
| Path | Contents |
|---|---|
| `docs/PROGRESS.md` | **Single source of truth**: current status, decisions log, findings, next steps |
| `docs/candidate-papers.md` | Paper screening list with status |
| `docs/papers/NN-name.md` | Deep analysis per paper (from `TEMPLATE.md`) |
| `docs/papers/comparison.md` | 5-paper comparison + baseline scorecard |
| `docs/datasets.md` | Dataset candidates + final decision |
| `docs/learning-roadmap.md` | Concept checklist |
| `docs/kaggle-workflow.md` | How code runs on Kaggle |
| `src/` | Reusable Python code (dataset, model, train, metrics) |
| `notebooks/` | Kaggle entry-point notebooks (thin: they call into `src/`) |
| `files/` (git-ignored) | Paper PDFs, local only; the shared copy is on Google Drive |

## Execution environment
- **All training runs on Kaggle** (GPU T4/P100). Code is written locally, pushed to GitHub, then **cloned inside a Kaggle notebook** and run with "Save & Run All". See `docs/kaggle-workflow.md`.
- The local machine is Windows with a GTX 1650 4GB and CPU-only PyTorch. Use it only for editing and tiny smoke tests.
- Datasets are Kaggle datasets (public, or uploaded by the team) mounted at `/kaggle/input/<name>/`. Never commit data.
- Write outputs (checkpoints, plots, metrics JSON) to `/kaggle/working/outputs/`.
- Code must use **configurable paths** (config/CLI args) so it runs both on Kaggle and locally.

## Conventions
- PyTorch. Use `timm` for backbones, `segmentation-models-pytorch` for U-Nets, `albumentations` for augmentation, and `pytorch-grad-cam`.
- Fix seeds and log hyperparameters. Every experiment saves a `metrics.json` + config.
- Metrics: classification uses Acc/Precision/Recall/F1/AUC, segmentation uses Dice/IoU, anomaly detection uses AUROC/AUPRC.
- Split train/val/test once with a fixed seed and save the split file. Never tune on test.

## Rules for agents
1. Before working: read `AGENTS.md` and `docs/PROGRESS.md`.
2. **After any meaningful change or finding, update `docs/PROGRESS.md`.** That means the status, a dated entry in the decision/finding log, and next steps.
3. Don't invent paper results, dataset sizes or links. Mark anything unverified as "verify".
4. Don't commit PDFs, datasets, checkpoints or secrets (`.gitignore` covers them).

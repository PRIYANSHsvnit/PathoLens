# PROGRESS: Project State (single source of truth)

> Update this after every work session. Newest log entries go on top.
> Any teammate or AI assistant should understand the project from this file + `AGENTS.md`.

## Current status
- **Phase:** Month 1, Week 1 (Concepts + paper screening + dataset search)
- **Started:** 2026-12-03
- **Baseline paper:** not chosen
- **Dataset:** not chosen (Plan A: vet dog/cat X-ray, Plan B: human chest X-ray)
- **Code:** repo skeleton only, no model code yet

## Milestones
| # | Milestone | Target | Status |
|---|---|---|---|
| 1 | Repo + docs skeleton | Week 1 | ✅ done |
| 2 | Core concepts covered by all members | Week 1 | ⬜ |
| 3 | ~10–15 papers screened | Week 1 | ⬜ |
| 4 | Dataset decided (Plan A or B) | End of Week 1 | ⬜ |
| 5 | Final 5 papers deeply analysed | Week 2 | ⬜ |
| 6 | Baseline paper selected (scorecard) | End of Week 2 | ⬜ |
| 7 | Data pipeline + EDA notebook on Kaggle | Week 3 | ⬜ |
| 8 | Baseline trained, metrics recorded | Week 3–4 | ⬜ |
| 9 | Grad-CAM / visualisations, comparison with paper | Week 4 | ⬜ |
| 10 | Presentation ready | End of Week 4 | ⬜ |

## Open questions
- [ ] Can we access Krunal's / Sir's dog-cat X-ray data, or must we use public data? (email Sir)
- [ ] Does a public vet thoracic X-ray dataset with masks/boxes exist? (check the Xiao et al. 2025 review)

## Decisions log
| Date | Decision | Why |
|---|---|---|
| 2026-12-03 | Project name: **PathoLens** | Short, covers detection + localization, domain-neutral |
| 2026-12-03 | All training on Kaggle; code in GitHub, cloned into notebooks | Local GPU (GTX 1650 4GB) is too small |
| 2026-12-03 | Prefer veterinary thoracic X-ray; human CXR as fallback | Aligns with supervisor group's research (Krunal PDF); vet masks are scarce |
| 2026-12-03 | Dussert 2025 (VLM animal behaviour) excluded from the final 5 | Not disease-related |

## Findings log
<!-- Format: ### YYYY-MM-DD: who: short title, then bullets -->
### 2026-12-03: Initial review of Drive files
- **Krunal PDF** (15-slide proposal): "Detection and Classification of Thoracic and Musculoskeletal Diseases in Dogs and Cats Using X-ray and CT Images". Gaps stated: few vet datasets, single-disease models, no X-ray+CT fusion, no XAI, poor generalization, no lesion localization. Its 10 references are our main paper source.
- **MWA-Net** (IEEE TIM 2025): attention-guided CNN for diabetic retinopathy grading. A classification candidate. Code availability: verify.
- **UltraSam** (IJCARS 2025): SAM-style ultrasound segmentation foundation model, code public. Segmentation/Transformer candidate (fine-tune only).
- **Veterinary Imaging X-ray/Ultrasound doc:** background notes only.

## Experiments
| ID | Date | Notebook / config | Dataset | Model | Key metrics | Notes |
|---|---|---|---|---|---|---|
| | | | | | | |

## Next steps
1. Email Sir about dataset access.
2. Everyone: Core section of `docs/learning-roadmap.md`.
3. Split `docs/candidate-papers.md` and screen 3–4 papers each.
4. Set up Kaggle accounts (phone-verify for GPU) and do a test run of `docs/kaggle-workflow.md`.

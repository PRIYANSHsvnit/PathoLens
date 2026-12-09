# Candidate Papers (Screening List)

Screen each paper quickly (abstract, figures, results table, code link) before doing a deep analysis. Aim for **5 final papers covering different approaches**: at least one each for classification, segmentation, anomaly detection, and a Transformer-based method.

Status: `todo` → `screened` → `selected` / `rejected`

> ⚠️ Verify every link, code repo and dataset yourself. Some entries below are leads that still need confirming.

## Already in our Drive

| Paper | Task | Approach | Notes | Status |
|---|---|---|---|---|
| Das et al., *Multidimensional Weighted Attention-Guided Network for Diabetic Retinopathy Grading* (IEEE TIM, 2025) | Classification | Attention-guided CNN (MWA-Net) | Fundus images, binary + multiclass grading. Check whether code is public | todo |
| Meyer et al., *UltraSam: A Foundation Model for Ultrasound* (IJCARS, 2025) | Segmentation (+ prompted classification) | SAM-style ViT foundation model | Code + weights public: github.com/CAMMA-public/UltraSam. Fine-tuning is feasible, full training is not | todo |
| Dussert et al., *Zero-shot animal behaviour classification with VLMs* (Methods Ecol Evol, 2025) | Classification (behaviour) | Vision-language models, zero-shot | Not about disease, so background reading only | rejected |

## From the Krunal PDF references (veterinary)

| Paper | Task | Notes | Status |
|---|---|---|---|
| [1] Banzato et al., *Automatic classification of canine thoracic radiographs using deep learning* (Sci Rep, 2021) | Classification | CNN (ResNet-50), ~3,600 dog thoracic X-rays. Strong vet baseline. Check dataset availability | todo |
| [2] Banzato et al., *AI-based algorithm for classification of thoracic radiographs in cats* (Front Vet Sci, 2021) | Classification | Feline counterpart of [1] | todo |
| [3] Boissady et al., *Deep learning vs humans for vertebral heart scale in cats and dogs* (Front Vet Sci, 2021) | Regression / keypoints | Cardiac size measurement | todo |
| [4] Dumortier et al., *CNN to detect pulmonary abnormalities in cat lateral radiographs* (Sci Rep, 2022) | Classification | CNN, cats | todo |
| [5] Park et al., *Detection of spondylosis deformans in dog X-rays* (Front Vet Sci, 2024) | Detection / localization | Musculoskeletal, has localization | todo |
| [7] Park et al., *Detecting narrowed intervertebral disc spaces in dogs* (Front Vet Sci, 2024) | Detection / localization | Musculoskeletal | todo |
| [9] Xiao et al., *Review of DL in veterinary diagnostics* (Front Vet Sci, 2025) | Review | Good for finding more papers and datasets | todo |
| [10] Nielsen et al., *VET-DINO: Multi-view distillation in veterinary imaging* (arXiv, 2025) | Representation learning | Self-supervised ViT, the Transformer angle | todo |

## Additional leads (general medical imaging)

| Paper | Task | Why consider it | Status |
|---|---|---|---|
| Chen et al., *TransUNet* (2021; extended version in MedIA 2024) | Segmentation | Hybrid CNN-Transformer, public code, widely reproduced | todo |
| Ronneberger et al., *U-Net* (MICCAI 2015) | Segmentation | Foundational. Read for understanding, not as one of the "recent" 5 | todo |
| Isensee et al., *nnU-Net* (Nature Methods, 2021) | Segmentation | Strong self-configuring segmentation baseline | todo |
| Roth et al., *PatchCore: Towards Total Recall in Industrial Anomaly Detection* (CVPR 2022) | Anomaly detection | Simple, trains only on normal images, gives heatmaps | todo |
| Cai et al., *MedIAnomaly: comparative study of anomaly detection in medical images* (MedIA, 2025) | Anomaly detection | Benchmark covering chest X-ray, with public code | todo |
| Zhang et al., *Regressive Vision Transformer for dog cardiomegaly assessment* (Sci Rep, ~2024) | Classification / keypoints | Public dog thoracic X-ray dataset (VHS). Verify | todo |

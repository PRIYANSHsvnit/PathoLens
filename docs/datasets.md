# Dataset Candidates

**Decision deadline: end of Week 1.**

What we need, ideally from one dataset:
- Class labels (normal vs. diseased / disease types) for **classification**
- Pixel masks (or at least bounding boxes) for **segmentation / localization**
- Enough "normal" images to train **anomaly detection** on healthy data only

## Plan A: Veterinary (preferred, aligns with SVNIT vet imaging research)

| Dataset | Images | Labels | Masks? | Access | Status |
|---|---|---|---|---|---|
| Dog cardiomegaly / VHS dataset (Zhang et al.) | ~2,000 dog thoracic X-rays | Normal / borderline / cardiomegaly + keypoints | No (keypoints) | Verify | todo |
| Data from Krunal / Sir's group | ? | ? | ? | **Ask Sir** | todo |
| _add more found via the Xiao et al. 2025 review_ | | | | | |

## Plan B: Human chest X-ray (fallback, very well supported)

| Dataset | Images | Labels | Masks? | Access | Status |
|---|---|---|---|---|---|
| COVID-QU-Ex | ~33,900 CXR | Normal / Non-COVID pneumonia / COVID | Lung masks + infection masks (subset) | Kaggle | todo |
| SIIM-ACR Pneumothorax | ~12,000 CXR | Pneumothorax yes/no | Yes | Kaggle | todo |
| RSNA Pneumonia Detection | ~26,000 CXR | Pneumonia yes/no | Bounding boxes | Kaggle | todo |

## Decision
- **Chosen dataset:**
- **Reason:**
- **Split strategy (train/val/test, patient-level?):**

# Kaggle Workflow

**Write code locally → push to GitHub → Kaggle notebook clones the repo → "Save & Run All" (Save Version → Save & Run All (Commit)).**
A committed run keeps running after you close the browser, and its outputs are saved with the notebook version.

## One-time setup
1. Kaggle account → **Settings → phone verification** (required for GPU + internet).
2. Notebook settings: **Accelerator = GPU T4 x2 (or P100)**, **Internet = On**.
3. **If the GitHub repo is private:** create a GitHub fine-grained token (read-only, this repo only) →
   in the notebook, **Add-ons → Secrets** → add `GITHUB_TOKEN`, and attach it to the notebook.
4. Dataset: **Add Input** → search Kaggle datasets. If it isn't there, **Create → New Dataset** and upload it (keep it private if licence requires).
   It mounts read-only at `/kaggle/input/<dataset-slug>/`.

## Standard first cells of every notebook

```python
# Cell 1: get the latest code
import os, subprocess
REPO = "github.com/<user>/<repo>.git"          # <- edit once
BRANCH = "main"
try:                                            # private repo: use the Kaggle secret
    from kaggle_secrets import UserSecretsClient
    token = UserSecretsClient().get_secret("GITHUB_TOKEN")
    url = f"https://{token}@{REPO}"
except Exception:                               # public repo
    url = f"https://{REPO}"
!rm -rf /kaggle/working/repo
!git clone --depth 1 -b {BRANCH} {url} /kaggle/working/repo
%cd /kaggle/working/repo
!git log -1 --oneline                           # records exactly which code version ran
```

```python
# Cell 2: install extra packages (torch/torchvision are preinstalled on Kaggle)
!pip install -q timm segmentation-models-pytorch albumentations grad-cam torchmetrics
!python scripts/check_env.py
```

```python
# Cell 3: paths
DATA_DIR = "/kaggle/input/<dataset-slug>"       # <- edit
OUT_DIR  = "/kaggle/working/outputs"
os.makedirs(OUT_DIR, exist_ok=True)
```

Then call code in `src/` (e.g. `!python -m src.train --data {DATA_DIR} --out {OUT_DIR}`).

## Rules
- Keep logic in `src/`. Notebooks should only orchestrate and visualise.
- Before "Save & Run All", do a quick interactive run with a tiny subset/1 epoch to catch errors.
- After each run: copy key metrics into the **Experiments** table in `docs/PROGRESS.md` (with the commit hash from Cell 1 and the Kaggle notebook version).
- Kaggle limits: ~30 GPU hours/week per account, 12 h max per session, `/kaggle/working` ≈ 20 GB.

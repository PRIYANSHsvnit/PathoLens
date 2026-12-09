"""Quick environment check: run this locally and on Kaggle/Colab before starting work."""
import platform
import sys

print(f"Python : {sys.version.split()[0]} ({platform.system()})")

try:
    import torch

    print(f"PyTorch: {torch.__version__}")
    if torch.cuda.is_available():
        props = torch.cuda.get_device_properties(0)
        print(f"GPU    : {props.name} ({props.total_memory / 1024**3:.1f} GB)")
    else:
        print("GPU    : not available. If you have an NVIDIA GPU, install the CUDA build of PyTorch.")
except ImportError:
    print("PyTorch: NOT INSTALLED (pip install -r requirements.txt)")

for pkg in ["torchvision", "timm", "segmentation_models_pytorch", "albumentations", "sklearn", "cv2"]:
    try:
        mod = __import__(pkg)
        print(f"{pkg:<28} OK  {getattr(mod, '__version__', '')}")
    except ImportError:
        print(f"{pkg:<28} MISSING")

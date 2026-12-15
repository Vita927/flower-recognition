import argparse, shutil
from pathlib import Path
from scipy.io import loadmat

p = argparse.ArgumentParser()
p.add_argument("--jpg", required=True)
p.add_argument("--labels", required=True)
p.add_argument("--setid", required=True)
p.add_argument("--out", required=True)
a = p.parse_args()

labels = loadmat(a.labels)["labels"].ravel()
ids = loadmat(a.setid)
splits = {
    "train": ids["trnid"].ravel(),
    "val":   ids["valid"].ravel(),
    "test":  ids["tstid"].ravel(),
}

for split, idx in splits.items():
    for i in idx:
        cls = int(labels[i - 1]) - 1
        dst = Path(a.out) / split / f"{cls:03d}"
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copy(Path(a.jpg) / f"image_{i:05d}.jpg", dst)
    print(split, len(idx))
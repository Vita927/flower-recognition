import argparse, json, time
from pathlib import Path
import torch, torch.nn as nn
from torchvision import datasets, transforms, models

p = argparse.ArgumentParser()
p.add_argument("--data", required=True)
p.add_argument("--out", default="artifacts")
p.add_argument("--epochs", type=int, default=12)
p.add_argument("--bs", type=int, default=32)
p.add_argument("--lr", type=float, default=3e-4)
a = p.parse_args()

out = Path(a.out); out.mkdir(exist_ok=True)
dev = "cuda" if torch.cuda.is_available() else "cpu"
print("device:", dev)

norm = transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
tf_train = transforms.Compose([
    transforms.RandomResizedCrop(224, scale=(0.6, 1.0)),
    transforms.RandomHorizontalFlip(),
    transforms.ColorJitter(0.2, 0.2, 0.2),
    transforms.ToTensor(), norm])
tf_eval = transforms.Compose([
    transforms.Resize(256), transforms.CenterCrop(224),
    transforms.ToTensor(), norm])

root = Path(a.data)
ds = {
    "train": datasets.ImageFolder(root / "train", tf_train),
    "val":   datasets.ImageFolder(root / "val", tf_eval),
    "test":  datasets.ImageFolder(root / "test", tf_eval),
}
dl = {k: torch.utils.data.DataLoader(v, batch_size=a.bs, shuffle=(k == "train"), num_workers=0)
      for k, v in ds.items()}
n_classes = len(ds["train"].classes)

model = models.mobilenet_v3_large(weights=models.MobileNet_V3_Large_Weights.DEFAULT)
model.classifier[3] = nn.Linear(model.classifier[3].in_features, n_classes)
model.to(dev)

opt = torch.optim.AdamW(model.parameters(), lr=a.lr, weight_decay=1e-4)
sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=a.epochs)
loss_fn = nn.CrossEntropyLoss(label_smoothing=0.1)

def evaluate(loader):
    model.eval(); c1 = c5 = n = 0
    with torch.no_grad():
        for x, y in loader:
            x, y = x.to(dev), y.to(dev)
            top5 = model(x).topk(5, dim=1).indices
            c1 += (top5[:, 0] == y).sum().item()
            c5 += (top5 == y[:, None]).any(dim=1).sum().item()
            n += len(y)
    return c1 / n, c5 / n

history, best = [], 0.0
for ep in range(a.epochs):
    model.train(); t0 = time.time(); tot = 0
    for x, y in dl["train"]:
        x, y = x.to(dev), y.to(dev)
        opt.zero_grad()
        loss = loss_fn(model(x), y)
        loss.backward(); opt.step()
        tot += loss.item() * len(y)
    sched.step()
    v1, v5 = evaluate(dl["val"])
    history.append({"epoch": ep + 1, "train_loss": tot / len(ds["train"]), "val_top1": v1, "val_top5": v5})
    print(history[-1], f"{time.time()-t0:.0f}s")
    if v1 > best:
        best = v1
        torch.save(model.state_dict(), out / "model.pt")

# финальная оценка лучшей модели на тесте
model.load_state_dict(torch.load(out / "model.pt", map_location=dev))
t1, t5 = evaluate(dl["test"])
print(f"TEST top1={t1:.4f} top5={t5:.4f}")
json.dump({"history": history, "test_top1": t1, "test_top5": t5},
          open(out / "metrics.json", "w"), indent=2)

# экспорт в ONNX
model.eval().cpu()
torch.onnx.export(model, torch.randn(1, 3, 224, 224), out / "model.onnx",
                  input_names=["input"], output_names=["logits"],
                  dynamic_axes={"input": {0: "batch"}}, opset_version=17)
print("saved:", out)
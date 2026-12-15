import json, matplotlib.pyplot as plt
m = json.load(open("artifacts/metrics.json"))
h = m["history"]
ep = [x["epoch"] for x in h]
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].plot(ep, [x["train_loss"] for x in h]); ax[0].set_title("Train loss"); ax[0].set_xlabel("epoch")
ax[1].plot(ep, [x["val_top1"] for x in h], label="top-1")
ax[1].plot(ep, [x["val_top5"] for x in h], label="top-5")
ax[1].legend(); ax[1].set_title("Validation accuracy"); ax[1].set_xlabel("epoch")
plt.tight_layout(); plt.savefig("artifacts/curves.png", dpi=150)
print("saved artifacts/curves.png")
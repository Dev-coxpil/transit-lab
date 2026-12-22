from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
t = np.arange(0, 27, 10/1440)                 # days, 10-min sampling
period, t0, dur, depth = 3.51, 1.2, 0.12, 0.01

def fold(t):
    """Time from the nearest mid-transit, in days."""
    return (t - t0 + period/2) % period - period/2

def running_median(y, half=72):
    return np.array([np.median(y[max(0, i-half):i+half+1])
                     for i in range(y.size)])

phase = fold(t)
x = np.abs(phase) / (dur/2)                   # 0 = centre, 1 = edge
box = np.where(x < 1, 1.0, 0.0)
vee = np.where(x < 1, 1 - x, 0.0)

trend = 1 + 0.005*np.sin(2*np.pi*t/11)
noise = rng.normal(0, 0.002, t.size)          # same noise for both

edges = np.linspace(-3.6, 3.6, 37)            # hours, 12-min bins
centres = (edges[:-1] + edges[1:]) / 2
hours = phase * 24

fig, axes = plt.subplots(1, 2, sharey=True, figsize=(11, 4))
for ax, name, shape in zip(axes, ["Box", "V-shaped"], [box, vee]):
    flux = (1 - depth*shape)*trend + noise
    flat = flux / running_median(flux)

    binned = [np.median(flat[(hours >= lo) & (hours < hi)])
              for lo, hi in zip(edges[:-1], edges[1:])]

    base = np.median(flat[x >= 1])
    core = base - np.median(flat[x < 0.5])
    wings = base - np.median(flat[(x >= 0.5) & (x < 1)])
    print(f"{name}: core={core:.4f} wings={wings:.4f} ratio={core/wings:.1f}")

    ax.plot(hours, flat, ".", color="grey", ms=2, alpha=0.5)
    ax.plot(centres, binned, "ko-", ms=4)
    ax.set_xlim(-3.6, 3.6)
    ax.set_title(name)
    ax.set_xlabel("Hours from mid-transit")

axes[0].set_ylabel("Detrended flux")
fig.tight_layout()
Path("figures").mkdir(exist_ok=True)
fig.savefig("figures/exercise1.png", dpi=150)
plt.show()
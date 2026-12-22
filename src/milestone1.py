from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
t = np.arange(0, 27, 10/1440)          # days, 10-min sampling
period, t0, dur, depth = 3.5, 1.2, 0.12, 0.01

phase = (t - t0 + period/2) % period - period/2
in_tr = np.abs(phase) < dur/2

trend = 1 + 0.005*np.sin(2*np.pi*t/11)  # slow variability
flux = (1 - depth*in_tr)*trend + rng.normal(0, 0.002, t.size)

# Detrend with a ~1-day running median
half = 72
baseline = np.array([np.median(flux[max(0, i-half):i+half+1])
                     for i in range(t.size)])
flat = flux / baseline

scatter = np.std(flat[~in_tr])
measured = np.median(flat[~in_tr]) - np.median(flat[in_tr])
snr = measured/scatter*np.sqrt(in_tr.sum())
print(f"scatter={scatter:.4f} depth={measured:.4f} SNR={snr:.1f}")

fig, ax = plt.subplots(2, 1, sharex=True, figsize=(10, 6))
ax[0].plot(t, flux, "k.", ms=2)
ax[0].plot(t, baseline, "r")
ax[0].set_ylabel("Raw flux")
ax[1].plot(t, flat, "k.", ms=2)
ax[1].set_ylabel("Detrended flux")
ax[1].set_xlabel("Time (days)")
Path("figures").mkdir(exist_ok=True)
fig.savefig("figures/milestone1.png", dpi=150)
plt.show()
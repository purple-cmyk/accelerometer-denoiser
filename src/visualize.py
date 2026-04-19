import matplotlib.pyplot as plt

def plot_filtered_signals(raw, spike_removed, moving_avg, median, exp_smoothed, save_path):
    plt.figure(figsize=(14, 7))

    plt.plot(raw, label="Raw Signal", linewidth=1.5, alpha=0.7)
    plt.plot(spike_removed, label="Spike Removed", linewidth=2)
    plt.plot(moving_avg, label="Moving Average", linewidth=2)
    plt.plot(median, label="Median Filter", linewidth=2)
    plt.plot(exp_smoothed, label="Exponential Smoothing", linewidth=2)

    plt.title("Accelerometer Magnitude: Raw vs Filtered Signals", fontsize=15)
    plt.xlabel("Sample Index", fontsize=12)
    plt.ylabel("Acceleration Magnitude", fontsize=12)
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.show()


def plot_axes(x, y, z):
    fig, axes = plt.subplots(3, 1, figsize=(14, 10), sharex=True)

    axes[0].plot(x, label="X-axis", linewidth=1.8)
    axes[0].set_title("X-axis Accelerometer Signal")
    axes[0].grid(True, linestyle="--", alpha=0.4)
    axes[0].legend()

    axes[1].plot(y, label="Y-axis", linewidth=1.8)
    axes[1].set_title("Y-axis Accelerometer Signal")
    axes[1].grid(True, linestyle="--", alpha=0.4)
    axes[1].legend()

    axes[2].plot(z, label="Z-axis", linewidth=1.8)
    axes[2].set_title("Z-axis Accelerometer Signal")
    axes[2].set_xlabel("Sample Index")
    axes[2].grid(True, linestyle="--", alpha=0.4)
    axes[2].legend()

    plt.tight_layout()
    plt.show()
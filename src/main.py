import csv
from loader import load_accelerometer_data
from filters import (
    compute_magnitude,
    remove_spikes,
    moving_average,
    median_filter,
    exponential_smoothing
)
from metrics import compute_metrics, mean_absolute_difference
from visualize import plot_filtered_signals, plot_axes


import os
import csv

def save_processed_data(file_path, raw, spike_removed, moving_avg, median, exp_smoothed):
    # Create folder if it doesn't exist
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "raw_magnitude",
            "spike_removed",
            "moving_average",
            "median_filter",
            "exp_smoothing"
        ])

        for i in range(len(raw)):
            writer.writerow([
                raw[i],
                spike_removed[i],
                moving_avg[i],
                median[i],
                exp_smoothed[i]
            ])

def print_metrics(name, signal):
    metrics = compute_metrics(signal)
    mad = mean_absolute_difference(signal)

    print(f"\n{name}")
    print("-" * 30)
    print(f"Mean                : {metrics['mean']:.6f}")
    print(f"Variance            : {metrics['variance']:.6f}")
    print(f"Standard Deviation  : {metrics['std_dev']:.6f}")
    print(f"Mean Abs Difference : {mad:.6f}")


def main():
    file_path = "../data/raw_accelerometer.csv"
    data = load_accelerometer_data(file_path)

    x = data["x"]
    y = data["y"]
    z = data["z"]

    magnitude = compute_magnitude(x, y, z)

    spike_removed = remove_spikes(magnitude, threshold=0.15)
    moving_avg = moving_average(spike_removed, window_size=5)
    median = median_filter(spike_removed, window_size=5)
    exp_smoothed = exponential_smoothing(spike_removed, alpha=0.3)

    print_metrics("Raw Magnitude", magnitude)
    print_metrics("Spike Removed", spike_removed)
    print_metrics("Moving Average", moving_avg)
    print_metrics("Median Filter", median)
    print_metrics("Exponential Smoothing", exp_smoothed)

    save_processed_data(
        "outputs/processed_data.csv",
        magnitude,
        spike_removed,
        moving_avg,
        median,
        exp_smoothed
    )

    plot_axes(x, y, z)
    plot_filtered_signals(
        magnitude,
        spike_removed,
        moving_avg,
        median,
        exp_smoothed,
        "outputs/signal_plot.png"
    )


if __name__ == "__main__":
    main()
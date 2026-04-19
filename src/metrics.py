import statistics

def compute_metrics(signal):
    if len(signal) < 2:
        return {
            "mean": signal[0] if signal else 0,
            "variance": 0,
            "std_dev": 0
        }

    return {
        "mean": statistics.mean(signal),
        "variance": statistics.variance(signal),
        "std_dev": statistics.stdev(signal)
    }


def mean_absolute_difference(signal):
    if len(signal) < 2:
        return 0

    total = 0
    for i in range(1, len(signal)):
        total += abs(signal[i] - signal[i - 1])

    return total / (len(signal) - 1)
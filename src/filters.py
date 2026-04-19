import math

def compute_magnitude(x, y, z):
    magnitude = []
    for i in range(len(x)):
        value = math.sqrt(x[i]**2 + y[i]**2 + z[i]**2)
        magnitude.append(value)
    return magnitude


def moving_average(signal, window_size=5):
    filtered = []
    for i in range(len(signal)):
        start = max(0, i - window_size + 1)
        window = signal[start:i + 1]
        avg = sum(window) / len(window)
        filtered.append(avg)
    return filtered


def median_filter(signal, window_size=5):
    filtered = []
    for i in range(len(signal)):
        start = max(0, i - window_size + 1)
        window = signal[start:i + 1]
        sorted_window = sorted(window)
        mid = len(sorted_window) // 2

        if len(sorted_window) % 2 == 0:
            median = (sorted_window[mid - 1] + sorted_window[mid]) / 2
        else:
            median = sorted_window[mid]

        filtered.append(median)
    return filtered


def exponential_smoothing(signal, alpha=0.3):
    if not signal:
        return []

    filtered = [signal[0]]
    for i in range(1, len(signal)):
        smoothed = alpha * signal[i] + (1 - alpha) * filtered[i - 1]
        filtered.append(smoothed)
    return filtered


def remove_spikes(signal, threshold=0.15):
    if not signal:
        return []

    cleaned = [signal[0]]
    for i in range(1, len(signal)):
        if abs(signal[i] - cleaned[i - 1]) > threshold:
            cleaned.append(cleaned[i - 1])
        else:
            cleaned.append(signal[i])
    return cleaned
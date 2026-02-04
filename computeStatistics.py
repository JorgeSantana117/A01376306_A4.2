"""
Script to compute basic statistics (mean, median, mode, variance, std dev).
"""
# pylint: disable=invalid-name
import sys
import time

def get_data_from_file(filename):
    """
    Reads numbers from a file and returns them as a list of floats.
    """
    numbers = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                clean_line = line.strip()
                if not clean_line:
                    continue
                try:
                    numbers.append(float(clean_line))
                except ValueError:
                    print(f"ERROR: Invalid data skipped: '{clean_line}'")
    except FileNotFoundError:
        print(f"ERROR: File '{filename}' not found.")
        sys.exit(1)
    return numbers

def calculate_statistics(data):
    """
    Calculates and returns basic statistics from the data list.
    """
    count_n = len(data)
    if count_n == 0:
        return None

    total_sum = sum(data)
    mean = total_sum / count_n

    sorted_data = sorted(data)
    if count_n % 2 == 0:
        median = (sorted_data[count_n // 2 - 1] + sorted_data[count_n // 2]) / 2
    else:
        median = sorted_data[count_n // 2]

    counts = {}
    for x in data:
        counts[x] = counts.get(x, 0) + 1
    max_count = max(counts.values())
    modes = [val for val, count in counts.items() if count == max_count]
    mode = modes[0] if len(modes) == 1 else modes

    variance = sum((x - mean) ** 2 for x in data) / (count_n - 1) if count_n > 1 else 0.0
    std_dev = variance ** 0.5

    return {
        "Count": count_n, "Mean": mean, "Median": median,
        "Mode": mode, "Variance": variance, "Std Dev": std_dev
    }

def main():
    """
    Main function to compute statistics and display results.
    """
    if len(sys.argv) != 2:
        print("Usage: python computeStatistics.py fileWithData.txt")
        sys.exit(1)

    start_time = time.time()
    data = get_data_from_file(sys.argv[1])
    stats = calculate_statistics(data)
    elapsed_time = time.time() - start_time

    if stats:
        output = (
            f"{'STATISTIC':<20} | {'VALUE':<15}\n"
            f"{'-' * 38}\n"
            f"{'Count':<20} | {stats['Count']:<15}\n"
            f"{'Mean':<20} | {stats['Mean']:<15.4f}\n"
            f"{'Median':<20} | {stats['Median']:<15.4f}\n"
            f"{'Mode':<20} | {str(stats['Mode']):<15}\n"
            f"{'Variance':<20} | {stats['Variance']:<15.4f}\n"
            f"{'Std Dev':<20} | {stats['Std Dev']:<15.4f}\n"
            f"{'-' * 38}\n"
            f"Execution time: {elapsed_time:.4f} seconds"
        )
        print(output)
        with open("StatisticsResults.txt", "w", encoding='utf-8') as f:
            f.write(output)

if __name__ == "__main__":
    main()

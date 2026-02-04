"""
Script to identify unique words in a text file and count their frequencies.
"""
# pylint: disable=invalid-name
import sys
import time

def clean_and_count(input_filename):
    """
    Reads the file, cleans the words, and returns counts and grand total.
    """
    word_counts = {}
    total = 0
    try:
        with open(input_filename, 'r', encoding='utf-8') as file:
            for line in file:
                for word in line.split():
                    # Clean word: alphanumeric and lowercase
                    cleaned = "".join(c.lower() for c in word if c.isalnum())
                    if cleaned:
                        word_counts[cleaned] = word_counts.get(cleaned, 0) + 1
                        total += 1
        return word_counts, total
    except FileNotFoundError:
        print(f"ERROR: File '{input_filename}' not found.")
        return None, 0

def bubble_sort(items):
    """
    Manually sorts a list of tuples by frequency (descending).
    """
    n = len(items)
    for i in range(n):
        for j in range(0, n - i - 1):
            if items[j][1] < items[j + 1][1]:
                items[j], items[j + 1] = items[j + 1], items[j]
    return items

def main():
    """
    Main function to execute word counting, sorting, and result logging.
    """
    if len(sys.argv) != 2:
        print("Usage: python wordCount.py fileWithData.txt")
        return

    start_time = time.time()
    counts, total = clean_and_count(sys.argv[1])

    if counts is not None:
        sorted_items = bubble_sort(list(counts.items()))
        elapsed_time = time.time() - start_time

        output = [f"{'WORD':<15} | {'FREQUENCY':<10}", "-" * 30]
        for word, freq in sorted_items:
            output.append(f"{word:<15} | {freq:<10}")

        output.append("-" * 30)
        output.append(f"GRAND TOTAL: {total}")
        output.append(f"Execution time: {elapsed_time:.4f} seconds")

        final_output = "\n".join(output)
        print(final_output)

        with open("WordCountResults.txt", 'w', encoding='utf-8') as f:
            f.write(final_output)

if __name__ == "__main__":
    main()

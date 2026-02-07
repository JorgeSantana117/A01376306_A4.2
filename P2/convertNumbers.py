"""
Script to convert numbers to binary and hexadecimal (32-bit).
"""
# pylint: disable=invalid-name
import sys
import time

def to_binary_32bit(number):
    """
    Convert an integer to 32-bit binary (Two's complement).
    """
    if number < 0:
        number += (1 << 32)
    if number == 0:
        return "0"
    binary = ""
    while number > 0:
        binary = str(number % 2) + binary
        number //= 2
    return binary or "0"

def to_hex_32bit(number):
    """
    Convert an integer to 32-bit hexadecimal (Two's complement).
    """
    if number < 0:
        number += (1 << 32)
    hex_chars = "0123456789ABCDEF"
    hexa = ""
    temp_n = number
    while temp_n > 0:
        hexa = hex_chars[temp_n % 16] + hexa
        temp_n //= 16
    return hexa or "0"

def main():
    """
    Main function to process numerical conversions and time execution.
    """
    if len(sys.argv) != 2:
        print("Usage: python convertNumbers.py fileWithData.txt")
        return

    start_time = time.time()
    header = f"{'ITEM':<6} | {'DECIMAL':<10} | {'BINARY':<35} | {'HEX':<10}"
    results = [header, "-" * 70]

    try:
        with open(sys.argv[1], 'r', encoding='utf-8') as file:
            item_count = 1
            for line in file:
                raw = line.strip()
                if not raw:
                    continue
                try:
                    val = int(float(raw))
                    binary = to_binary_32bit(val)
                    hexa = to_hex_32bit(val)
                    results.append(f"{item_count:<6} | {val:<10} | "
                                   f"{binary:<35} | {hexa:<10}")
                    item_count += 1
                except ValueError:
                    print(f"ERROR: Invalid data skipped: '{raw}'")
    except FileNotFoundError:
        print(f"ERROR: File '{sys.argv[1]}' not found.")
        return

    elapsed_time = time.time() - start_time
    results.append("-" * 70)
    results.append(f"Execution time: {elapsed_time:.4f} seconds")

    final_output = "\n".join(results)
    print(final_output)
    with open("ConvertionResults.txt", 'w', encoding='utf-8') as f:
        f.write(final_output)

if __name__ == "__main__":
    main()

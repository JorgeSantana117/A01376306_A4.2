# Assignment A4.2 – Python Programming Exercises

**Student ID:** A01376306

## Overview

This repository contains the solution for **Assignment 4.2**, which is divided into three independent Python programs:

* **P1 – Compute Statistics**
* **P2 – Convert Numbers**
* **P3 – Word Count**

Each part includes:

* The Python source code
* Input test cases
* Expected/obtained results
* A pylint compliance screenshot

The goal of the assignment is to practice Python programming, file handling, basic data processing, and code quality verification using **pylint**.

---

## Project Structure

```
A4.2/
│
├── P1/
│   ├── computeStatistics.py
│   ├── pylint_check.png
│   ├── source/
│   │   ├── TC1.txt ... TC7.txt
│   │   └── A4.2.P1.Results-errata.txt
│   └── results/
│       ├── StatisticsResults_TC1.txt ... TC7.txt
│
├── P2/
│   ├── convertNumbers.py
│   ├── pylint_check.png
│   ├── source/
│   │   ├── TC1.txt ... TC4.txt
│   │   └── A4.2.P2.Results.txt
│   └── results/
│       ├── ConvertionResults_TC1.txt ... TC4.txt
│
├── P3/
│   ├── wordCount.py
│   ├── pylint_check.png
│   ├── source/
│   │   ├── TC1.txt ... TC5.txt
│   │   └── TC1.Results.txt ... TC5.Results.txt
│   └── results/
│       ├── WordCountResults_TC1.txt ... TC5.txt
│
└── README.md
```

---

## P1 – Compute Statistics

**File:** `computeStatistics.py`

### Description

This program reads a text file containing numeric values and computes basic statistics, such as:

* Count of numbers
* Minimum value
* Maximum value
* Mean (average)

### Input

* Text files located in `P1/source/`
* Each file contains one numeric value per line

### Output

* Results are written to text files in `P1/results/`
* Each output file corresponds to its input test case

---

## P2 – Convert Numbers

**File:** `convertNumbers.py`

### Description

This program reads numeric values from an input file and converts them into different representations (for example, decimal, binary, hexadecimal, etc., depending on the assignment specification).

### Input

* Test case files located in `P2/source/`

### Output

* Conversion results stored in `P2/results/`

---

## P3 – Word Count

**File:** `wordCount.py`

### Description

This program analyzes a text file and counts:

* Total number of words
* Occurrences of each word

The output is formatted and saved to a result file.

### Input

* Text files located in `P3/source/`

### Output

* Word count results saved in `P3/results/`

---

## Code Quality

* All programs were checked using **pylint**
* The pylint results are included as screenshots (`pylint_check.png`) in each project folder
* The code follows Python style and readability best practices

---

## How to Run

From the root directory or the corresponding `P1`, `P2`, or `P3` folder:

```bash
python computeStatistics.py <input_file>
python convertNumbers.py <input_file>
python wordCount.py <input_file>
```

Make sure you are using **Python 3.x**.

---

## Notes

* All test cases provided by the assignment were executed
* Output files included in the repository reflect the expected behavior of each program

---

## Author

**Jorge Santana**
Assignment A4.2

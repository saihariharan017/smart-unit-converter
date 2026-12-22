
# Smart Unit Converter

A Python command-line application that converts units
of Length, Weight, and Temperature.

## Features

- Length: km, m, cm, inch
- Weight: kg, g, lb
- Temperature: C, F, K
- Input validation and error handling
- Prevents temperatures below absolute zero
- Repeat conversions without restarting
- Automated testing using pytest

## Requirements

- Python 3.8 or higher
- pytest

## Installation

Install pytest:

    python -m pip install pytest

## Run the Application

    python converter.py

## Run Tests

    python -m pytest -v

## Sample Session

===== SMART UNIT CONVERTER =====

Select a category:
1. Length
2. Weight
3. Temperature
4. Quit

Enter your choice: 3
Enter value: 100

Units: C, F, K
Convert from: C
Convert to: F

Result: 100 C = 212.0000 F

Thank you for using Smart Unit Converter!

## Project Structure

smart-unit-converter/
    converter.py
    test_converter.py
    README.md

## Technologies Used

- Python
- Pytest
- Command Line Interface (CLI)

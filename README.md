# Calculator lab project
## How to run it
Run: python3 calculator.py
Operations: + - * / (two numbers)
python3 calculator.py
./run.sh
6 * 7 = 42.0
How to stop = Ctrl + C
Python 3
pytest
source ~/sccm4910/bin/activate
./check.sh
echo$?
Expected output: 5 passed, QUALITY GATE PASSED
exit status - check.sh returns 0 when all tests pass
if test fails, a non-zero exit status is returned and script stops because it uses set -e.

# Batch Calculator
## Project Description

This project extends my existing Python calculator to process multiple calculations from a CSV file 

The calculator supports addition, subtraction, multiplication and division.

It also handles invalid calculations without crashing the program.

## Acceptance Criteria

- Perform addition, subtraction, multiplication and division.
- Accept positive and negative numbers
- Accept decimal numbers
- Handle whitespace in inputs
- Return an error for unknown operations
- Return an error for invalid numbers
- Return an error when dividing by zero
- Keep the original calculator working

## Acknowledgements

This project builds on the calculator developed during my SCCM4910 DevOps labs.

The batch_calculator.py and batch_runner.py starter files were provided as part of the coursework student pack.

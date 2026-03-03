# Day 7 – Python Dev Environment Setup

## Overview
This project implements a Developer Onboarding Script that verifies:

- Python version (>= 3.10)
- Virtual environment activation
- Required packages (pylint, black, numpy, requests)
- Internet connectivity
- Disk space (warn if <1GB)
- Generates setup_report.txt

## How to Run

Activate virtual environment:
onboarding_env\Scripts\Activate
Run script:

python onboard.py

Verbose mode:

python onboard.py --verbose

Auto-fix missing packages:

python onboard.py --fix


## Pylint Score
Final score: 9.5/10

# Lab 1: Grade Generator Calculator

A two-part project that calculates student grades and manages CSV file archives.

## Project Overview

This project consists of:

1. **grade-generator.py**: Interactive Python application for calculating final grades
2. **organizer.sh**: Bash script for archiving CSV files with timestamps

## Features

### Part 1: Python Grade Generator

- Interactive grade input collection
- Input validation (grades 0-100, category FA/SA, positive weights)
- Weighted grade calculations
- Pass/Fail determination (50% requirement in both categories)
- GPA calculation (5.0 scale)
- CSV export functionality

### Part 2: Shell Script Organizer

- Automatic archive directory creation
- CSV file detection and processing
- Timestamp-based file renaming
- Comprehensive logging of all operations
- File content archival

## Project Structure

```
Lab1/
├── README.md              # Project documentation
├── grade-generator.py     # Python grade calculator
├── organizer.sh          # Shell script for CSV archival
├── tests/                # Test files directory
├── examples/             # Example files
└── archive/              # Created by organizer.sh (contains archived CSVs)
```

## Requirements

- Python 3.6 or higher
- Bash shell (Linux/macOS/WSL)
- No external Python libraries required (uses standard library)

## Installation

1. Clone the repository:

```bash
git clone <your-repo-url>
cd Lab1
```

2. Make scripts executable:

```bash
chmod +x grade-generator.py organizer.sh
```

## Usage

### Running the Grade Generator

```bash
./grade-generator.py
```

Or:

```bash
python3 grade-generator.py
```

#### Interactive Prompts:

1. **Assignment Name**: Enter the name (e.g., "Group Coding Lab")
2. **Category**: Enter "FA" for Formative or "SA" for Summative
3. **Grade Obtained**: Enter grade between 0-100
4. **Weight**: Enter positive weight value
5. **Continue**: Enter 'y' to add more assignments or 'n' to finish

#### Example Session:

```
=============================================================
GRADE GENERATOR CALCULATOR
=============================================================

--- Enter Assignment Details ---
Assignment Name: Midterm Exam
Category (FA for Formative, SA for Summative): SA
Grade Obtained (0-100): 85
Weight: 40
✓ Assignment 'Midterm Exam' added successfully!

Add another assignment? (y/n): y

--- Enter Assignment Details ---
Assignment Name: Quiz 1
Category (FA for Formative, SA for Summative): FA
Grade Obtained (0-100): 90
Weight: 20
✓ Assignment 'Quiz 1' added successfully!

Add another assignment? (y/n): n
```

#### Output:

- Console summary with all calculations
- `grades.csv` file containing all assignment data

### Running the Organizer

After generating grades, archive the CSV file:

```bash
./organizer.sh
```

This will:

1. Create an `archive/` directory (if it doesn't exist)
2. Find all `.csv` files in the current directory
3. Rename them with timestamps (e.g., `grades-20251117-143000.csv`)
4. Move them to the `archive/` directory
5. Log all actions to `organizer.log`

## Validation Rules

### Grade Generator Validations:

- **Grades**: Must be between 0 and 100
- **Categories**: Only "FA" or "SA" (case-insensitive)
- **Weights**: Must be positive numbers
- **Pass/Fail**: Requires ≥50% in BOTH FA and SA categories

### Calculation Formulas:

- **Weighted Grade**: `(Grade / 100) × Weight`
- **Total Grade**: `Sum of FA weighted grades + Sum of SA weighted grades`
- **GPA**: `(Total Grade / 100) × 5.0`

## File Formats

### grades.csv Format:

```csv
Assignment,Category,Grade,Weight
Midterm Exam,SA,85.0,40.0
Quiz 1,FA,90.0,20.0
Lab Assignment,FA,95.0,15.0
Final Project,SA,88.0,25.0
```

### organizer.log Format:

```
[2025-11-17 14:30:00] Created archive directory: archive
[2025-11-17 14:30:00] Found 1 CSV file(s) to archive
========================================
[2025-11-17 14:30:00] Archiving: grades.csv -> archive/grades-20251117-143000.csv

--- Content of grades.csv ---
Assignment,Category,Grade,Weight
Midterm Exam,SA,85.0,40.0
...
--- End of grades.csv ---
========================================
[2025-11-17 14:30:00] Successfully archived: grades-20251117-143000.csv
```

## Error Handling

### Python Script:

- Invalid grade range: Re-prompts user
- Invalid category: Re-prompts user
- Invalid weight: Re-prompts user
- Empty assignment name: Re-prompts user
- Keyboard interrupt: Graceful exit

### Shell Script:

- Missing CSV files: Logs message and exits gracefully
- Archive creation failure: Reports error
- Move operation failure: Logs failure for specific file

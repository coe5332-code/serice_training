"""
CSV Diagnostic Tool - Find and Fix Malformed CSV Rows

Usage:
    python csv_diagnostic.py provision.csv

This tool will:
1. Identify problematic rows
2. Show exactly what's wrong
3. Generate a cleaned CSV file
"""

import csv
import sys
from pathlib import Path
from typing import List, Tuple


def diagnose_csv(filepath: str, expected_columns: int = None) -> List[Tuple[int, str]]:
    """
    Diagnose CSV file for parsing issues.

    Returns:
        List of (line_number, issue_description) tuples
    """
    issues = []

    with open(filepath, "r", encoding="cp1252", errors="replace") as f:
        # Read header
        header_line = f.readline().strip()
        header_cols = header_line.split(",")

        if expected_columns is None:
            expected_columns = len(header_cols)

        print(f"📊 CSV Header Analysis")
        print(f"   Expected columns: {expected_columns}")
        print(f"   Header: {', '.join(header_cols)}")
        print(f"\n{'='*70}\n")

        line_num = 1
        problematic_lines = []

        # Check each line
        for line_num, line in enumerate(f, start=2):  # Start at 2 (after header)
            # Count fields (simple split - won't handle quotes properly)
            simple_count = len(line.split(","))

            if simple_count != expected_columns:
                problematic_lines.append((line_num, line.strip(), simple_count))

                if len(problematic_lines) <= 10:  # Show first 10
                    issues.append(
                        (
                            line_num,
                            f"Found {simple_count} fields, expected {expected_columns}",
                        )
                    )

    return issues, problematic_lines, expected_columns


def fix_csv(input_path: str, output_path: str = None):
    """
    Create a cleaned version of the CSV by:
    1. Reading with Python's csv module (handles quotes)
    2. Skipping malformed rows
    3. Writing cleaned data
    """
    if output_path is None:
        input_file = Path(input_path)
        output_path = (
            input_file.parent / f"{input_file.stem}_cleaned{input_file.suffix}"
        )

    print(f"🔧 Attempting to fix CSV...")
    print(f"   Input:  {input_path}")
    print(f"   Output: {output_path}\n")

    rows_read = 0
    rows_written = 0
    rows_skipped = 0
    skipped_lines = []

    with open(input_path, "r", encoding="cp1252", errors="replace") as infile:
        # Read header
        reader = csv.reader(infile, quoting=csv.QUOTE_MINIMAL)
        header = next(reader)
        expected_cols = len(header)

        with open(output_path, "w", newline="", encoding="utf-8") as outfile:
            writer = csv.writer(outfile, quoting=csv.QUOTE_MINIMAL)
            writer.writerow(header)  # Write header

            for line_num, row in enumerate(reader, start=2):
                rows_read += 1

                # Check if row has correct number of columns
                if len(row) != expected_cols:
                    rows_skipped += 1
                    skipped_lines.append(
                        (line_num, len(row), row[:5])
                    )  # Save first 5 fields
                    continue

                writer.writerow(row)
                rows_written += 1

    print(f"✅ CSV Cleaning Complete!")
    print(f"   Rows read:    {rows_read}")
    print(f"   Rows written: {rows_written}")
    print(f"   Rows skipped: {rows_skipped}")

    if skipped_lines:
        print(f"\n⚠️  Skipped Lines (first 10):")
        for line_num, col_count, preview in skipped_lines[:10]:
            print(f"   Line {line_num}: {col_count} columns")
            print(f"      Preview: {', '.join(str(x) for x in preview)}")

    return output_path


def main():
    if len(sys.argv) < 2:
        print("Usage: python csv_diagnostic.py <csv_file> [--fix]")
        print("\nExample:")
        print("  python csv_diagnostic.py provision.csv")
        print("  python csv_diagnostic.py provision.csv --fix")
        sys.exit(1)

    filepath = sys.argv[1]
    should_fix = "--fix" in sys.argv

    if not Path(filepath).exists():
        print(f"❌ File not found: {filepath}")
        sys.exit(1)

    print(f"🔍 Analyzing CSV: {filepath}\n")

    # Diagnose
    issues, problematic_lines, expected_cols = diagnose_csv(filepath)

    if not issues:
        print("✅ No issues found! CSV appears to be well-formed.")
        return

    print(f"❌ Found {len(issues)} problematic rows:\n")

    for line_num, description in issues[:10]:  # Show first 10
        print(f"   Line {line_num}: {description}")

    if len(issues) > 10:
        print(f"   ... and {len(issues) - 10} more issues")

    print(f"\n📝 Problematic Line Examples:")
    for line_num, line, col_count in problematic_lines[:5]:
        print(f"\n   Line {line_num} ({col_count} columns):")
        print(f"   {line[:200]}...")  # First 200 chars

    if should_fix:
        print(f"\n{'='*70}")
        fix_csv(filepath)
    else:
        print(f"\n{'='*70}")
        print(f"💡 To automatically fix these issues, run:")
        print(f"   python csv_diagnostic.py {filepath} --fix")


if __name__ == "__main__":
    main()

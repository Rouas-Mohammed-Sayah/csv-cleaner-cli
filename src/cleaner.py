import argparse
from pathlib import Path
import pandas as pd


def clean_csv(input_path: Path, output_path: Path) -> dict:
    """Clean whitespace, drop duplicate records, fill missing numbers, and save CSV."""
    df = pd.read_csv(input_path)
    initial_rows = len(df)

    # Select string/object columns cleanly for pandas compatibility
    text_cols = df.select_dtypes(include=["object", "string"]).columns
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip()

    # Check duplicates across content columns (excluding 'id' if present)
    dedup_cols = [c for c in df.columns if c.lower() != "id"] or list(df.columns)
    df = df.drop_duplicates(subset=dedup_cols, keep="first")

    # Fill missing numeric values with column median
    num_cols = df.select_dtypes(include="number").columns
    for col in num_cols:
        if df[col].isna().any():
            df[col] = df[col].fillna(df[col].median())

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)

    return {
        "initial_rows": initial_rows,
        "cleaned_rows": len(df),
        "output_file": str(output_path),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean and standardize a CSV file.")
    parser.add_argument("--input", required=True, type=Path, help="Path to input CSV")
    parser.add_argument("--output", required=True, type=Path, help="Path to output CSV")
    args = parser.parse_args()

    stats = clean_csv(args.input, args.output)
    print("CSV cleaning completed.")
    print(f"Initial rows : {stats['initial_rows']}")
    print(f"Cleaned rows : {stats['cleaned_rows']}")
    print(f"Saved to     : {stats['output_file']}")


if __name__ == "__main__":
    main()
from pathlib import Path
import pandas as pd

from src.cleaner import clean_csv


def test_clean_csv_removes_duplicates_and_fills_missing(tmp_path: Path) -> None:
    raw_csv = tmp_path / "sample_raw.csv"
    output_csv = tmp_path / "cleaned.csv"

    raw_csv.write_text(
        "id,department,tickets_resolved,avg_minutes\n"
        "1, Network ,10,25.0\n"
        "2,Support,20,15.0\n"
        "3,Network,10,25.0\n"
        "4,Support,,30.0\n",
        encoding="utf-8",
    )

    summary = clean_csv(raw_csv, output_csv)
    cleaned_df = pd.read_csv(output_csv)

    assert summary["initial_rows"] == 4
    assert summary["cleaned_rows"] == 3
    assert cleaned_df.loc[0, "department"] == "Network"
    assert cleaned_df["tickets_resolved"].isna().sum() == 0

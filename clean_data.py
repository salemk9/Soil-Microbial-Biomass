"""Conservatively clean the soil microbial biomass dataset.

This script creates an analysis-ready CSV by removing exact duplicate rows
and rows missing variables required for the proposed research question. It
does not remove rows merely because optional fields are missing. It also
creates a small text report describing what changed.

Example:
    python clean_data.py \
        --input "data/Soil_Microbial_Biomass_C_N_P_spatial (1).csv" \
        --output data/soil_microbial_biomass_c_n_p_spatial_cleaned.csv
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import pandas as pd


MISSING_VALUES = ["", " ", "NA", "N/A", "na", "n/a", "null", "None", "-", "--", "."]

NUMERIC_COLUMNS = [
    "Latitude",
    "Longitude",
    "MAT",
    "MAP",
    "Soil_microbial_biomass_carbon",
    "Soil_microbial_biomass_nitrogen",
    "Soil_microbial_biomass_phosphorus",
    "Soil_organic_carbon",
    "Total_nitrogen",
    "Total_organic_phosphorus",
    "pH",
    "Upper_depth",
    "Lower_depth",
    "Reference_number",
]

# These are the variables required for the proposed research question.
REQUIRED_ANALYSIS_COLUMNS = [
    "Soil_microbial_biomass_carbon",
    "Biome",
    "Depth_midpoint_cm",
    "Method",
]


def clean_text_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Trim whitespace while preserving missing values."""
    text_columns = df.select_dtypes(include=["object"]).columns
    for column in text_columns:
        df[column] = df[column].map(
            lambda value: value.strip() if isinstance(value, str) else value
        )
        df[column] = df[column].replace(MISSING_VALUES, pd.NA)
    return df


def parse_depth_range(value: object) -> tuple[float | None, float | None]:
    """Extract lower and upper depth from values such as 0~10 or 0-10."""
    if pd.isna(value):
        return None, None

    # These fields represent positive depth/elevation ranges. Treat the
    # hyphen in values such as 147-350 as a separator, not a negative sign.
    numbers = re.findall(r"\d*\.?\d+", str(value))
    if len(numbers) < 2:
        return None, None

    first, second = float(numbers[0]), float(numbers[1])
    return min(first, second), max(first, second)


def clean_dataset(input_path: Path, output_path: Path, report_path: Path) -> None:
    # The second row contains units, not an observation.
    try:
        df = pd.read_csv(
            input_path,
            skiprows=[1],
            na_values=MISSING_VALUES,
            keep_default_na=True,
            encoding="utf-8-sig",
        )
    except UnicodeDecodeError:
        # This dataset contains at least one non-UTF-8 character in its notes.
        # latin-1 can decode every byte and preserves the original text.
        df = pd.read_csv(
            input_path,
            skiprows=[1],
            na_values=MISSING_VALUES,
            keep_default_na=True,
            encoding="latin-1",
        )

    original_rows, original_columns = df.shape

    # Standardize column names and text values.
    df.columns = [str(column).strip() for column in df.columns]
    df = clean_text_columns(df)

    # Convert only columns that are supposed to be numeric.
    for column in NUMERIC_COLUMNS:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    # Keep the original depth text and add analysis-friendly depth columns.
    if "Depth" in df.columns:
        df = df.rename(columns={"Depth": "Depth_raw"})
        parsed_depth = df["Depth_raw"].map(parse_depth_range)
        df["Depth_lower_cm"] = parsed_depth.map(lambda pair: pair[0])
        df["Depth_upper_cm"] = parsed_depth.map(lambda pair: pair[1])
        df["Depth_midpoint_cm"] = (
            df["Depth_lower_cm"] + df["Depth_upper_cm"]
        ) / 2

    # Preserve the original elevation text because some values are ranges
    # such as 147-350. Add a midpoint only when a range can be parsed safely.
    if "Elevation" in df.columns:
        df = df.rename(columns={"Elevation": "Elevation_raw"})
        elevation_parts = df["Elevation_raw"].map(parse_depth_range)
        df["Elevation_lower_m"] = elevation_parts.map(lambda pair: pair[0])
        df["Elevation_upper_m"] = elevation_parts.map(lambda pair: pair[1])
        df["Elevation_midpoint_m"] = (
            df["Elevation_lower_m"] + df["Elevation_upper_m"]
        ) / 2

    # Preserve the original date and add a parsed date column.
    if "Date" in df.columns:
        df["Date_parsed"] = pd.to_datetime(
            df["Date"], errors="coerce", format="mixed"
        )

    # Remove exact duplicate observations. This only removes rows that match
    # every original field exactly; repeated measurements with different
    # values are preserved.
    rows_before_duplicates = len(df)
    df = df.drop_duplicates().reset_index(drop=True)
    duplicates_removed = rows_before_duplicates - len(df)

    # Remove rows missing variables required for the proposed research
    # question. Optional fields such as phosphorus remain allowed to be
    # missing because they are not needed for this analysis.
    required_columns_present = [
        column for column in REQUIRED_ANALYSIS_COLUMNS if column in df.columns
    ]
    rows_before_missing = len(df)
    if required_columns_present:
        df = df.dropna(subset=required_columns_present).reset_index(drop=True)
    missing_rows_removed = rows_before_missing - len(df)

    # Put the most important analysis fields first, while retaining everything.
    preferred_columns = [
        "Country",
        "Biome",
        "Vegetation",
        "Soil_microbial_biomass_carbon",
        "Soil_microbial_biomass_nitrogen",
        "Soil_microbial_biomass_phosphorus",
        "Depth_raw",
        "Depth_lower_cm",
        "Depth_upper_cm",
        "Depth_midpoint_cm",
        "Method",
        "Reference_number",
    ]
    ordered_columns = [
        column for column in preferred_columns if column in df.columns
    ] + [column for column in df.columns if column not in preferred_columns]
    df = df[ordered_columns]

    output_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)

    report_lines = [
        "Soil microbial biomass data-cleaning report",
        "=" * 45,
        f"Input file: {input_path}",
        f"Output file: {output_path}",
        f"Original rows: {original_rows}",
        f"Original columns: {original_columns}",
        f"Output rows: {len(df)}",
        f"Output columns: {len(df.columns)}",
        f"Exact duplicate rows removed: {duplicates_removed}",
        f"Rows missing required analysis fields removed: {missing_rows_removed}",
        "Required analysis fields: "
        + ", ".join(required_columns_present),
        "",
        "Missing values by column:",
    ]
    missing_counts = df.isna().sum().sort_values(ascending=False)
    for column, count in missing_counts.items():
        if count:
            report_lines.append(f"  {column}: {int(count)}")

    report_lines.extend(
        [
            "",
            "Rows missing optional fields were retained.",
            "Review the cleaning choices with Dr. Xu before statistical analysis.",
        ]
    )
    report_path.write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    print(f"Saved cleaned data to: {output_path}")
    print(f"Saved report to: {report_path}")
    print(f"Rows preserved: {len(df)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        required=True,
        help="Path to the original CSV file",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/soil_microbial_biomass_c_n_p_spatial_cleaned.csv"),
        help="Path for the cleaned CSV",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=Path("reports/cleaning_report.txt"),
        help="Path for the cleaning report",
    )
    args = parser.parse_args()
    clean_dataset(args.input, args.output, args.report)


if __name__ == "__main__":
<<<<<<< HEAD
    main()
=======
    main()
>>>>>>> refs/remotes/origin/main

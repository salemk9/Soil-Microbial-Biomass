"""Analyze the relationship between biome, sampling depth, and microbial carbon.

Research question:
    How is soil microbial biomass carbon associated with biome type, and does
    sampling depth modify this association?

The model includes measurement method as a control variable because different
methods could produce systematically different measurements.

Example:
    python analyze_biomass.py \
        --input data/soil_microbial_biomass_c_n_p_spatial_cleaned.csv \
        --output analysis_results
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # Allows plots to be saved in Codespaces.

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import statsmodels.formula.api as smf


CARBON = "Soil_microbial_biomass_carbon"
BIOME = "Biome"
DEPTH = "Depth_midpoint_cm"
METHOD = "Method"


def filename_safe(text: str) -> str:
    """Convert a biome name into a safe filename."""
    text = re.sub(r"[^a-zA-Z0-9]+", "_", text.strip().lower())
    return text.strip("_")


def load_and_prepare_data(input_path: Path) -> pd.DataFrame:
    """Load the cleaned file and prepare analysis columns."""
    df = pd.read_csv(input_path, encoding="utf-8-sig")

    required = [CARBON, BIOME, DEPTH]
    missing_columns = [column for column in required if column not in df.columns]
    if missing_columns:
        raise ValueError(
            "The input file is missing required columns: "
            + ", ".join(missing_columns)
        )

    # Clean text and numeric fields one more time before analysis.
    for column in [BIOME, METHOD]:
        if column in df.columns:
            df[column] = df[column].astype("string").str.strip()

    df[CARBON] = pd.to_numeric(df[CARBON], errors="coerce")
    df[DEPTH] = pd.to_numeric(df[DEPTH], errors="coerce")

    # Remove rows that cannot answer the research question.
    analysis_columns = [CARBON, BIOME, DEPTH]
    if METHOD in df.columns:
        analysis_columns.append(METHOD)

    before = len(df)
    df = df.dropna(subset=analysis_columns).copy()
    df = df.drop_duplicates().reset_index(drop=True)

    # Carbon values must be nonnegative for log1p transformation.
    df = df[df[CARBON] >= 0].copy()
    df["log_carbon"] = np.log1p(df[CARBON])

    removed = before - len(df)
    print(f"Rows available for analysis: {len(df)}")
    print(f"Rows removed during final validation: {removed}")
    return df


def select_focus_biomes(df: pd.DataFrame) -> tuple[list[str], pd.DataFrame]:
    """Select focus biomes using the box plot median and overall mean.

    The box plot's center line is the median, so the highest and lowest
    biomes are selected by median. The closest-to-average biome is selected
    by comparing each biome mean with the overall dataset mean.
    """
    overall_mean = df[CARBON].mean()
    overall_median = df[CARBON].median()
    summary = df.groupby(BIOME)[CARBON].agg(
        observations="count",
        mean_carbon="mean",
        median_carbon="median",
        standard_deviation="std",
        minimum="min",
        maximum="max",
    )
    summary["absolute_difference_from_overall_mean"] = (
        summary["mean_carbon"] - overall_mean
    ).abs()

    highest = summary["median_carbon"].idxmax()
    lowest = summary["median_carbon"].idxmin()
    remaining = summary.drop(index=[highest, lowest])
    closest = remaining["absolute_difference_from_overall_mean"].idxmin()

    selected = pd.DataFrame(
        [
            ["highest_boxplot_median_smbc", highest],
            ["closest_group_mean_to_overall_mean_smbc", closest],
            ["lowest_boxplot_median_smbc", lowest],
        ],
        columns=["selection_reason", BIOME],
    )
    selected = selected.merge(summary.reset_index(), on=BIOME, how="left")
    selected["overall_mean_carbon"] = overall_mean
    selected["overall_median_carbon"] = overall_median
    return [highest, closest, lowest], selected


def save_summaries(df: pd.DataFrame, output_dir: Path) -> list[str]:
    """Save counts, descriptive statistics, and selected biomes."""
    biome_summary = (
        df.groupby(BIOME)[CARBON]
        .agg(
            observations="count",
            mean_carbon="mean",
            median_carbon="median",
            standard_deviation="std",
            minimum="min",
            maximum="max",
        )
        .sort_values("median_carbon", ascending=False)
    )
    biome_summary.to_csv(output_dir / "biome_summary.csv")

    selected_biomes, selected_summary = select_focus_biomes(df)
    selected_summary.to_csv(output_dir / "selected_biomes.csv", index=False)

    method_summary = None
    if METHOD in df.columns:
        method_summary = (
            df.groupby(METHOD)[CARBON]
            .agg(
                observations="count",
                mean_carbon="mean",
                median_carbon="median",
                standard_deviation="std",
            )
            .sort_values("observations", ascending=False)
        )
        method_summary.to_csv(output_dir / "method_summary.csv")

    depth_summary = df[DEPTH].describe().to_frame(name="depth_cm")
    depth_summary.to_csv(output_dir / "depth_summary.csv")

    grouped = (
        df.groupby(BIOME)
        .agg(
            observations=(CARBON, "count"),
            median_depth_cm=(DEPTH, "median"),
            median_carbon=(CARBON, "median"),
        )
        .sort_values("observations", ascending=False)
    )
    grouped.to_csv(output_dir / "biome_depth_summary.csv")

    print("\nSelected biomes based on box-plot medians and overall mean:")
    print(selected_summary[["selection_reason", BIOME, "observations", "mean_carbon", "median_carbon"]].to_string(index=False))
    return selected_biomes


def save_plots(
    df: pd.DataFrame, output_dir: Path, selected_biomes: list[str]
) -> None:
    """Create visualizations relevant to the research question."""
    sns.set_theme(style="whitegrid")

    biome_order = (
        df.groupby(BIOME)["log_carbon"]
        .median()
        .sort_values(ascending=False)
        .index
    )

    # 1. Distribution of carbon by biome.
    plt.figure(figsize=(13, 7))
    sns.boxplot(data=df, x=BIOME, y=CARBON, order=biome_order)
    plt.xticks(rotation=45, ha="right")
    plt.xlabel("Biome")
    plt.ylabel("Soil microbial biomass carbon (mmol kg⁻¹)")
    plt.title("Soil Microbial Biomass Carbon by Biome")
    plt.tight_layout()
    plt.savefig(output_dir / "carbon_by_biome.png", dpi=300)
    plt.close()

    # 2. Create one separate raw-carbon/depth plot for each selected biome.
    # The old all-biome depth plot is intentionally no longer generated.
    for biome in selected_biomes:
        biome_df = df[df[BIOME] == biome].copy()
        plt.figure(figsize=(9, 7))
        sns.scatterplot(
            data=biome_df,
            x=CARBON,
            y=DEPTH,
            color="#3274a1",
            alpha=0.65,
            s=55,
        )
        plt.xlabel("Soil microbial biomass carbon (mmol kg⁻¹)")
        plt.ylabel("Sampling depth midpoint (cm)")
        plt.title(f"{biome}: SMBC and Sampling Depth")
        # Zoom in on the 0–20 cm range and place deeper soil lower.
        plt.ylim(20, 0)
        plt.tight_layout()
        plt.savefig(
            output_dir / f"depth_scatter_{filename_safe(biome)}.png",
            dpi=300,
        )
        plt.close()


def fit_model(df: pd.DataFrame, output_dir: Path) -> None:
    """Fit primary and measurement-method-controlled models."""
    # Primary model: directly matches the research question.
    primary_formula = f"log_carbon ~ C({BIOME}) * {DEPTH}"
    primary_model = smf.ols(
        formula=primary_formula, data=df
    ).fit(cov_type="HC3")

    (output_dir / "primary_model_summary.txt").write_text(
        primary_model.summary().as_text(), encoding="utf-8"
    )
    primary_model.params.to_frame("coefficient").to_csv(
        output_dir / "primary_model_coefficients.csv"
    )

    # Save the main statistical values for every model term.
    confidence_intervals = primary_model.conf_int()
    primary_statistics = pd.DataFrame(
        {
            "coefficient": primary_model.params,
            "standard_error": primary_model.bse,
            "t_value": primary_model.tvalues,
            "p_value": primary_model.pvalues,
            "ci_lower_95_percent": confidence_intervals[0],
            "ci_upper_95_percent": confidence_intervals[1],
        }
    )
    primary_statistics.to_csv(
        output_dir / "primary_model_statistics.csv"
    )

    # Save overall model-fit values separately because they describe the
    # entire model rather than one specific coefficient.
    model_fit_statistics = pd.DataFrame(
        {
            "value": [
                len(df),
                primary_model.rsquared,
                primary_model.rsquared_adj,
                primary_model.aic,
                primary_model.bic,
            ]
        },
        index=[
            "observations",
            "r_squared",
            "adjusted_r_squared",
            "aic",
            "bic",
        ],
    )
    model_fit_statistics.to_csv(
        output_dir / "model_fit_statistics.csv"
    )

    # Create a residual plot in the original carbon units. The model is fit
    # using log_carbon, so convert both observed and predicted values back to
    # mmol kg-1 before calculating these raw-scale residuals.
    observed_carbon = np.expm1(df["log_carbon"])
    predicted_carbon = np.expm1(primary_model.fittedvalues)
    raw_residuals = observed_carbon - predicted_carbon

    plt.figure(figsize=(9, 6))
    plt.scatter(
        predicted_carbon,
        raw_residuals,
        alpha=0.5,
        edgecolors="none",
    )
    plt.axhline(y=0, color="red", linestyle="--", linewidth=1.5)
    plt.xlabel("Predicted soil microbial biomass carbon (mmol kg⁻¹)")
    plt.ylabel("Residual carbon (mmol kg⁻¹)")
    plt.title("Primary Model Residuals in Original Carbon Units")
    plt.tight_layout()
    plt.savefig(output_dir / "primary_model_residuals_raw_units.png", dpi=300)
    plt.close()

    formulas_text = [
        "Primary research-question model",
        "===============================",
        primary_formula,
        "",
        "The biome-by-depth interaction tests whether the relationship between",
        "sampling depth and microbial carbon differs among biomes.",
    ]

    print("\nPrimary model formula:")
    print(primary_formula)
    print("\nPrimary model summary:")
    print(primary_model.summary())

    # Secondary model: checks whether the result changes after controlling for
    # measurement method. This is useful because method is not the focus of
    # the research question but may still affect reported carbon values.
    if METHOD in df.columns and df[METHOD].nunique() > 1:
        controlled_formula = (
            f"log_carbon ~ C({BIOME}) * {DEPTH} + C({METHOD})"
        )
        controlled_model = smf.ols(
            formula=controlled_formula, data=df
        ).fit(cov_type="HC3")

        (output_dir / "method_controlled_model_summary.txt").write_text(
            controlled_model.summary().as_text(), encoding="utf-8"
        )
        controlled_model.params.to_frame("coefficient").to_csv(
            output_dir / "method_controlled_coefficients.csv"
        )
        formulas_text.extend(
            [
                "",
                "Secondary method-controlled model",
                "==================================",
                controlled_formula,
                "",
                "Compare its biome-by-depth interaction terms with the primary",
                "model to see whether measurement method changes the conclusion.",
            ]
        )
        print("\nSecondary method-controlled model formula:")
        print(controlled_formula)

    (output_dir / "model_formulas.txt").write_text(
        "\n".join(formulas_text) + "\n", encoding="utf-8"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        required=True,
        help="Path to the cleaned CSV file",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("analysis_results"),
        help="Folder for summaries, figures, and model results",
    )
    args = parser.parse_args()

    args.output.mkdir(parents=True, exist_ok=True)
    df = load_and_prepare_data(args.input)
    selected_biomes = save_summaries(df, args.output)
    save_plots(df, args.output, selected_biomes)
    fit_model(df, args.output)

    print(f"\nAnalysis files saved to: {args.output}")


if __name__ == "__main__":
    main()

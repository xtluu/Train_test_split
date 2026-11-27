import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import matplotlib.colors as mcolors


def pie_chart(data: pd.DataFrame) -> bool:
    """Generate a pie chart showing dataset distribution."""

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("data must be a pandas DataFrame")

        required_columns = {"dataset", "samples"}
        if not required_columns.issubset(data.columns):
            raise ValueError(
                f"Missing columns: {required_columns - set(data.columns)}"
            )

        if data.empty:
            raise ValueError("DataFrame is empty")

        # Extract data
        dataset = data["dataset"].to_numpy()
        samples = data["samples"].to_numpy()

        if np.any(samples < 0):
            raise ValueError("samples cannot contain negative values")

        if samples.sum() == 0:
            raise ValueError("The total number of samples must be > 0")

        # Colors
        colors = list(mcolors.TABLEAU_COLORS.values())
        colors = (colors * ((len(samples) // len(colors)) + 1))[:len(samples)]

        # Highlight the smallest dataset
        min_samples = samples.min()
        explode = np.where(samples == min_samples, 0.1, 0)

        # Create figure
        fig, ax = plt.subplots(
            num="Exercice 05 : Split",
            figsize=(12, 7)
        )

        ax.pie(
            samples,
            explode=explode,
            labels=dataset,
            colors=colors,
            autopct="%1.1f%%",
            shadow=False,
            startangle=90,
            wedgeprops={
                "edgecolor": "white",
                "linewidth": 1
            }
        )

        ax.set_title("Dataset Split")
        ax.axis("equal")

        ax.legend(
            dataset,
            title="Dataset",
            loc="upper left",
            bbox_to_anchor=(1, 1)
        )

        plt.tight_layout()
        plt.show()

        return True

    except (TypeError, ValueError, KeyError) as e:
        print(f"Error [pie_chart()]: {e}")

    return False

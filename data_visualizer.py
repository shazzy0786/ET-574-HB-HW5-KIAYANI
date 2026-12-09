
import os
import urllib.request

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


DATA_URL = (
    "https://archive.ics.uci.edu/ml/"
    "machine-learning-databases/wine-quality/winequality-red.csv"
)


class WineData:
    """Load and analyze the UCI Wine Quality dataset."""

    def __init__(self, filename="winequality-red.csv"):
        self.filename = filename
        self.data = None

    def load_data(self):
        """Download the dataset if needed, then load it."""

        try:
            if not os.path.exists(self.filename):
                urllib.request.urlretrieve(DATA_URL, self.filename)

            self.data = pd.read_csv(self.filename, sep=";")

            if self.data.empty:
                raise ValueError("The dataset is empty.")

            return self.data

        except Exception as error:
            raise RuntimeError(
                f"Could not load dataset: {error}"
            ) from error

    def get_summary(self):
        """Return basic statistics about the dataset."""

        if self.data is None:
            raise ValueError("Load the dataset first.")

        return {
            "records": len(self.data),
            "average_quality": round(
                self.data["quality"].mean(), 2
            ),
            "average_alcohol": round(
                self.data["alcohol"].mean(), 2
            ),
            "columns": len(self.data.columns)
        }

    def plot_quality(self):
        """Create a Matplotlib bar chart."""

        if self.data is None:
            raise ValueError("Load the dataset first.")

        quality_counts = self.data["quality"].value_counts().sort_index()

        plt.figure(figsize=(9, 5))
        plt.bar(
            quality_counts.index.astype(str),
            quality_counts.values
        )

        plt.title("Red Wine Quality Distribution")
        plt.xlabel("Quality Rating")
        plt.ylabel("Number of Wine Samples")
        plt.grid(axis="y", alpha=0.3)
        plt.tight_layout()
        plt.show()

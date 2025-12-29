import pandas as pd


class AnimeDataLoader:
    def __init__(self, original_csv: str, processed_csv: str):
        self.original_csv = original_csv
        self.processed_csv = processed_csv

    def load_and_process(self) -> str:
        # Load raw CSV safely
        df = pd.read_csv(
            self.original_csv,
            encoding="utf-8",
            on_bad_lines="skip"
        ).dropna()

        # Some datasets have a typo: "sypnopsis" instead of "synopsis"
        synopsis_col = "synopsis" if "synopsis" in df.columns else "sypnopsis"

        # Validate required columns (based on what the dataset actually contains)
        required_cols = {"Name", "Genres", synopsis_col}
        missing = required_cols - set(df.columns)
        if missing:
            raise ValueError(
                f"Missing columns in CSV file: {missing}. "
                f"Found columns: {list(df.columns)}"
            )

        # Build a single text field for embeddings/RAG
        df["combined_info"] = (
            "Title: " + df["Name"].astype(str)
            + " Overview: " + df[synopsis_col].astype(str)
            + " Genres: " + df["Genres"].astype(str)
        )

        # Save only what you need for embeddings
        df[["combined_info"]].to_csv(
            self.processed_csv,
            index=False,
            encoding="utf-8"
        )

        return self.processed_csv

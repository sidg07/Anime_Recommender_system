import pandas as pd
import numpy as numpy


class AnimeDataLoader:
    def __init__(self, original_csv: str, preprocessed_csv: str):
        self.original_csv = original_csv
        self.preprocessed_csv = preprocessed_csv

    def load_and_preprocess(self):
        df = pd.read_csv(self.original_csv, encoding='utf-8',
                         on_bad_lines='skip').dropna()

        required_cols = {'Name', "Genres", "sypnopsis"}

        missing_cols = required_cols - set(df.columns)
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")

        df['combined_info'] = ("Title :" + df['Name'] + " Genres: " +
                               df['Genres'] + " Synopsis: " + df['sypnopsis'])

        df[['combined_info']].to_csv(
            self.preprocessed_csv, index=False, encoding="utf-8")

        return self.preprocessed_csv

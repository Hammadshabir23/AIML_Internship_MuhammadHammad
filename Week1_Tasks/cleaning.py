import pandas as pd
import numpy as np


def clean_data(df):

    data = df.copy()

    # Remove duplicate rows
    data = data.drop_duplicates()

    # Handle invalid age
    data.loc[
        (data['age'] < 15) |
        (data['age'] > 22),
        'age'
    ] = np.nan

    # Handle invalid grades
    for col in ['G1', 'G2', 'G3']:

        data.loc[
            (data[col] < 0) |
            (data[col] > 20),
            col
        ] = np.nan

    # Handle invalid parent education
    for col in ['Medu', 'Fedu']:

        data.loc[
            (data[col] < 0) |
            (data[col] > 4),
            col
        ] = np.nan

    # Fill numeric missing values
    numeric_columns = data.select_dtypes(
        include=np.number
    ).columns

    for col in numeric_columns:

        data[col] = data[col].fillna(
            data[col].median()
        )

    # Fill categorical missing values
    categorical_columns = data.select_dtypes(
        include='object'
    ).columns

    for col in categorical_columns:

        data[col] = data[col].fillna(
            data[col].mode()[0]
        )

    return data
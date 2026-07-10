"""Data processing utilities"""
import numpy as np
import pandas as pd
from typing import Union, List

def load_data(filepath: str) -> pd.DataFrame:
    """Load data from CSV or JSON"""
    if filepath.endswith('.csv'):
        return pd.read_csv(filepath)
    elif filepath.endswith('.json'):
        return pd.read_json(filepath)
    else:
        raise ValueError(f"Unsupported file format: {filepath}")

def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    """Preprocess data: handle missing values, normalize"""
    df = df.dropna()
    return df

def split_data(df: pd.DataFrame, test_size: float = 0.2) -> tuple:
    """Split data into train and test sets"""
    from sklearn.model_selection import train_test_split
    X = df.drop('target', axis=1) if 'target' in df.columns else df
    y = df['target'] if 'target' in df.columns else None
    
    if y is not None:
        return train_test_split(X, y, test_size=test_size, random_state=42)
    else:
        return train_test_split(X, test_size=test_size, random_state=42)

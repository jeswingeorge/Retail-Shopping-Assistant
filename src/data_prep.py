"""Stage 2: clean the raw Flipkart data and save it to data/processed.

Decisions come from notebooks/1.eda.ipynb:
- Prices are parsed to numbers. Missing prices are NOT imputed.
- Level 1 duplicates (all columns identical) are dropped.
- Rows with no title are dropped (no text to search).
- Level 3 duplicates (only category columns differ) are dropped.
- Level 2 rows (same title and seller, different price or image) are kept.
- Each product gets one 'text' column for search (see build_text).
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "data" / "raw" / "dataset.csv"
PROCESSED_PATH = ROOT / "data" / "processed" / "products.parquet"

PRICE_COLS = ["selling_price", "mrp"]
CATEGORY_COLS = ["category_1", "category_2", "category_3"]


def load_raw(path=RAW_PATH):
    """Read the raw CSV exactly as scraped."""
    return pd.read_csv(path)


def parse_price(series):
    """Turn '₹1,615' into 1615.0. Missing stays missing (NaN)."""
    return series.str.replace("₹", "").str.replace(",", "").astype(float)


def clean(df):
    """Apply the EDA decisions and return a new, cleaned DataFrame."""
    df = df.copy()

    for col in PRICE_COLS:
        df[col] = parse_price(df[col])

    # Category values have trailing spaces (e.g. 'Cricket '), strip them
    for col in CATEGORY_COLS:
        df[col] = df[col].str.strip()

    # Level 1: exact duplicates
    df = df.drop_duplicates()

    # No title = nothing to search
    df = df.dropna(subset=["title"])

    # Level 3: same product listed under several category paths
    product_cols = [c for c in df.columns if c not in CATEGORY_COLS]
    df = df.drop_duplicates(subset=product_cols)

    return df.reset_index(drop=True)


def build_text(row):
    """Join title, categories, highlights and description into one search text.

    Missing parts are skipped, so the text never contains 'nan'.
    """
    parts = [row["title"]]

    categories = [row[c] for c in CATEGORY_COLS if not pd.isna(row[c])]
    if categories:
        parts.append(" > ".join(categories))

    for col in ["highlights", "description"]:
        if not pd.isna(row[col]):
            parts.append(row[col].strip())

    return ". ".join(parts)


def add_text_column(df):
    """Add a 'text' column with one search text per product."""
    df = df.copy()
    df["text"] = df.apply(build_text, axis=1)
    return df


def save_processed(df, path=PROCESSED_PATH):
    """Save as Parquet so floats stay floats and nulls stay nulls."""
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(path, index=False)
    return path


if __name__ == "__main__":
    raw = load_raw()
    products = add_text_column(clean(raw))
    out = save_processed(products)
    print(f"raw rows: {len(raw)} -> clean rows: {len(products)}")
    print(f"saved to {out}")

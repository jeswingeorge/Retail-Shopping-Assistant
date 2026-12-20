# Flipkart Shopping Assistant
A learning project: semantic search, RAG and a chatbot over product data.

## Data credit
"Flipkart Product Dataset" by priyankkhanna on Kaggle (listed as CC BY 4.0).
Scraped from Flipkart. Used here as a learning demo only.
https://www.kaggle.com/datasets/priyankkhanna/flipkart-product-dataset-by-priyank-khanna

## Setup
Developed on Linux Mint. Packages are managed with [uv](https://docs.astral.sh/uv/).

    # one-time: install uv
    curl -LsSf https://astral.sh/uv/install.sh | sh

    # create the virtual environment and install packages
    uv venv --python 3.12
    source .venv/bin/activate
    uv pip install -r requirements.txt

    # add a new package later
    uv pip install <package>
    uv pip freeze > requirements.txt

    # run the app
    streamlit run app.py

Put the downloaded CSV in data/raw/ as dataset.csv, then build the processed file:

    python src/data_prep.py    # writes data/processed/products.parquet

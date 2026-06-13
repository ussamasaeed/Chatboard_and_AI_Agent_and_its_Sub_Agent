import os
from typing import Any

from kaggle.api.kaggle_api_extended import KaggleApi
from langchain.tools import tool


KAGGLE_DIR = os.path.join(os.path.expanduser("~"), ".kaggle")

ACCESS_TOKEN_PATH = os.path.join(KAGGLE_DIR, "access_token")

if not os.path.exists(ACCESS_TOKEN_PATH):
    raise FileNotFoundError(
        f"Kaggle access_token not found at: {ACCESS_TOKEN_PATH}"
    )

# Kaggle automatically detects ~/.kaggle
os.environ["KAGGLE_CONFIG_DIR"] = KAGGLE_DIR


def create_kaggle_api():
    api = KaggleApi()
    api.authenticate()
    return api


api = create_kaggle_api()


# ---------------- TOOL: SEARCH ----------------
@tool
def kaggle_search(query: str) -> list[dict[str, Any]]:
    """Search Kaggle datasets"""

    datasets = api.dataset_list(search=query)

    results = []

    for ds in datasets[:10]:
        results.append({
            "ref": ds.ref,
            "title": ds.title,
            "url": f"https://www.kaggle.com/{ds.ref}",
        })

    return results


# ---------------- TOOL: DOWNLOAD ----------------
@tool
def kaggle_download(dataset_ref: str) -> str:
    """Download Kaggle dataset"""

    target_dir = os.path.join(os.getcwd(), "datasets")
    os.makedirs(target_dir, exist_ok=True)

    api.dataset_download_files(
        dataset_ref,
        path=target_dir,
        unzip=True,
        quiet=False,
    )

    return f"Downloaded to {target_dir}"
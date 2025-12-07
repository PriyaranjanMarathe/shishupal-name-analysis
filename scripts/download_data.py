"""
Download and process India Names Dataset from Archive.org
"""
import os
import requests
from bs4 import BeautifulSoup
import pandas as pd
from pathlib import Path

# Base URLs
ARCHIVE_BASE_URL = "https://archive.org/download/india-names-dataset"
DATA_DIR = Path(__file__).parent.parent / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Create directories
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)


def get_available_files():
    """Scrape the archive.org directory to find available data files"""
    try:
        response = requests.get(ARCHIVE_BASE_URL, timeout=30)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        # Find all links that end with .csv or .csv.gz
        files = []
        for link in soup.find_all('a', href=True):
            href = link['href']
            if href.endswith('.csv') or href.endswith('.csv.gz') or href.endswith('.txt'):
                files.append(href)

        return files
    except Exception as e:
        print(f"Error fetching file list: {e}")
        return []


def download_file(filename, force=False):
    """Download a file from archive.org"""
    url = f"{ARCHIVE_BASE_URL}/{filename}"
    local_path = RAW_DATA_DIR / filename

    if local_path.exists() and not force:
        print(f"File {filename} already exists, skipping download")
        return local_path

    print(f"Downloading {filename}...")
    try:
        response = requests.get(url, timeout=60, stream=True)
        response.raise_for_status()

        with open(local_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        print(f"Downloaded {filename} successfully")
        return local_path
    except Exception as e:
        print(f"Error downloading {filename}: {e}")
        return None


def download_all_data():
    """Download all available name data files"""
    print("Fetching list of available files...")
    files = get_available_files()

    if not files:
        print("No files found. Trying direct download of known files...")
        # Try known file patterns
        known_files = [
            'andhra-pradesh.csv',
            'telangana.csv',
            'india-names-dataset.csv',
            'README.md'
        ]
        files = known_files

    print(f"Found {len(files)} files")
    downloaded_files = []

    for filename in files:
        local_path = download_file(filename)
        if local_path:
            downloaded_files.append(local_path)

    return downloaded_files


if __name__ == "__main__":
    print("Starting data download...")
    downloaded = download_all_data()
    print(f"\nDownload complete! {len(downloaded)} files downloaded to {RAW_DATA_DIR}")

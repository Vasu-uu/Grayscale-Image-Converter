# Grayscale image tools

Small Python utilities for turning color images into grayscale with OpenCV.

## Contents

- **`app.py`** — Streamlit web app: upload an image, view original and grayscale side by side, download the grayscale image (JPEG or PNG).
- **`convert_grayscale.py`** — CLI: pass a local image path; writes grayscale output (default `grayscale_result.jpg`, override with `-o`).

## Setup

```bash
python -m venv .venv
```

Activate the virtual environment (Windows PowerShell):

```bash
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the web app

```bash
streamlit run app.py
```

Then open the URL shown in the terminal (usually `http://localhost:8501`).

## Run the CLI

```bash
python convert_grayscale.py path/to/photo.jpg
python convert_grayscale.py path/to/photo.jpg -o out.png
```

## Requirements

- Python 3.10+ recommended
- See `requirements.txt` for packages

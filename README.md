# Intelligent Data Collection and Validation System

An interactive workflow simulation for **Data Collectors**, research assistants and data operations teams. It accepts records from a sample dataset, CSV upload or manual entry, validates fields, detects duplicates and exports clean data with an issue log.

## Features
- Three intake paths: bundled sample data, CSV upload and manual record entry.
- Required-field and email-format checks.
- Normalization of whitespace and email casing.
- Duplicate record-ID and duplicate-email detection.
- Source and collection-date provenance fields.
- Clean CSV and row-level validation issue exports.
- Summary metrics for received, valid, invalid and duplicate records.

## Run locally
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Tests
```bash
python -m unittest discover -s tests -v
```

## Practical job simulation
Use the sample records or upload a CSV from a mock field survey. Identify duplicate submissions, correct invalid email addresses, ensure every record has a source and collection date, and export the clean dataset plus issue log for the data owner.

## Results
The clean CSV contains records that pass the configured checks. The issue log preserves every submitted row and lists validation findings, supporting transparent correction and audit.

## Data and limitations
The dataset contains fictional names and reserved example email domains. Email validation is syntactic only; it does not prove an inbox exists or that consent was obtained. The demo is not a production personal-data collection service. Do not upload sensitive or real personal information.

## Screenshots
Capture the app showing validation metrics and the issue table as `screenshots/data-validation.png`, then embed it here.

## CI
GitHub Actions installs dependencies and runs unit tests on pushes and pull requests.

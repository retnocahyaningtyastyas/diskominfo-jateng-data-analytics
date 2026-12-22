# Diskominfo Jateng Data Analytics

An interactive data analytics application built with Python and Streamlit to explore relationships between datasets through data matching, aggregation, statistical correlation analysis, and AI-generated insights.

This project was developed as part of a data analytics internship experience at the Department of Communication and Informatics of Central Java Province (DISKOMINFO Jawa Tengah) and further refined as an independent portfolio project.

## Project Overview

The application enables users to analyze relationships between two datasets without requiring extensive manual data processing.

Users can upload CSV or Excel files, select a matching method, configure aggregation, and perform Pearson correlation analysis. The application also integrates Google's Gemini API to generate contextual statistical insights.

## Application Preview

### 1. Application Overview

![Application Overview](docs/screenshots/01-app-overview.png)

### 2. Dataset Matching and Aggregation

![Dataset Matching](docs/screenshots/02-data-matching.png)

### 3. Correlation Analysis

![Correlation Results](docs/screenshots/03-correlation-results.png)

### 4. Gemini AI Insights

![Gemini AI Insights](docs/screenshots/04-gemini-insights.png)

## Key Features

### 1. Flexible Dataset Input
- Upload two CSV or Excel (.xlsx) datasets.
- Preview uploaded datasets.
- Display dataset dimensions, including rows and columns.
- Validate file formats and dataset contents.

### 2. Three Dataset Matching Methods

**Automatic Matching**
- Detect common matching key candidates automatically.
- Select a shared column to connect two datasets.

**Manual Matching**
- Select matching columns independently from each dataset.
- Support different column names representing the same entity.

**Direct Analysis**
- Pair datasets based on row order.
- Validate equal row counts and require user confirmation.

### 3. Data Aggregation
Handle duplicate matching keys through configurable aggregation methods:

- Sum
- Mean
- Median
- Minimum
- Maximum
- First

### 4. Statistical Correlation Analysis
- Calculate Pearson correlation coefficients.
- Calculate statistical p-values.
- Classify correlation strength.
- Identify statistically significant relationships.
- Visualize relationships through interactive scatter plots.

### 5. Data Validation and Diagnostics
- Validate uploaded datasets.
- Handle missing and invalid numeric values.
- Detect constant variables.
- Report matched and unmatched records.
- Prevent invalid data pairs from entering correlation calculations.

### 6. AI-Powered Insights
Integrate Google Gemini API to generate contextual interpretations based on:
- Selected variables.
- Correlation coefficients and p-values.
- Matching methods.
- Aggregation configurations.
- Data quality information.

AI insights are optional and require a valid Gemini API key.

The application sends statistical summaries and analysis context to Gemini rather than the full uploaded dataset.

## Application Workflow

1. Upload two datasets.
2. Preview and inspect the uploaded data.
3. Select a matching method.
4. Configure matching keys when required.
5. Select numerical variables for analysis.
6. Configure aggregation if duplicate matching keys exist.
7. Run the analysis.
8. Review matching diagnostics and correlation results.
9. Explore the scatter plot.
10. Generate AI-powered insights if enabled.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and processing |
| SciPy | Statistical correlation analysis |
| Plotly | Interactive data visualization |
| OpenPyXL | Excel file processing |
| Google Gemini API | AI-generated statistical insights |

## Repository Structure

```text
diskominfo-jateng-data-analytics/
│
├── .streamlit/
│   └── config.toml
│
├── app/
│   ├── app.py
│   ├── data_matching.py
│   └── style.css
│
├── data/
│   ├── README.md
│   └── samples/
│       ├── customer_profiles.csv
│       └── customer_transactions.csv
│
├── docs/
│   ├── project-overview.md
│   └── screenshots/
│
├── results/
│   └── figures/
│
├── tests/
│   └── test_data_matching.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Git.
- A Google Gemini API key (optional, for AI insights).

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd diskominfo-jateng-data-analytics
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API

Create a `.streamlit/secrets.toml` file:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Alternatively, configure the `GEMINI_API_KEY` environment variable.

Never commit API keys or secret credentials to GitHub.

### 5. Run the Application

```bash
streamlit run app/app.py
```

The application will be available through the local Streamlit address displayed in your terminal.

## Sample Datasets

The repository includes two synthetic datasets created independently with AI assistance:

- `customer_profiles.csv`
- `customer_transactions.csv`

These datasets demonstrate customer-level matching and transaction aggregation.

They are intended for application demonstration and testing, not for representing actual customer behavior or official statistics.

See [Dataset Documentation](data/README.md) for further details.

## Testing

The project includes automated unit tests for dataset matching functionality.

Current testing results:

| Testing Type | Result |
|---|---|
| Manual functional testing | 31/31 passed |
| Automated unit testing | 11/11 passed |
| Dependency validation | No broken requirements |

Run automated tests using:

```bash
python -m unittest discover -s tests -v
```

## Statistical Considerations

The application currently uses Pearson correlation to measure linear relationships between two numerical variables.

Interpretation should consider:
- Data quality and valid observation counts.
- Matching accuracy.
- Aggregation choices.
- Statistical significance.
- The distinction between correlation and causation.

A statistically significant correlation does not establish a causal relationship.

## Privacy and Data Disclaimer

This repository is prepared as a public portfolio project.

It contains synthetic demonstration datasets and does not include confidential government datasets, internal dashboards, or institutional credentials.

Uploaded datasets are processed for analysis within the application. Users should only upload data they are authorized to process.

## Author

Developed and maintained as a data analytics portfolio project based on internship experience at DISKOMINFO Jawa Tengah.
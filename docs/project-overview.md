# Project Overview

## 1. Project Background

Diskominfo Jateng Data Analytics is an interactive data analytics application developed using Python and Streamlit.

The application originated from a data analytics internship project at the Department of Communication and Informatics of Central Java Province (DISKOMINFO Jawa Tengah).

It was further developed as an independent portfolio project to support flexible dataset exploration, data matching, statistical correlation analysis, and AI-assisted interpretation.

## 2. Project Objectives

The main objectives are:

- Simplify the process of exploring relationships between two datasets.
- Provide flexible dataset matching methods.
- Handle duplicate records through configurable aggregation.
- Perform statistical correlation analysis.
- Generate contextual statistical insights using Google's Gemini API.
- Provide an interactive interface for non-technical users.

## 3. Application Architecture

The application consists of three main components.

### A. User Interface Layer

Implemented in `app/app.py` using Streamlit.

Responsibilities:
- Dataset uploads and previews.
- Matching method selection.
- Variable selection.
- Aggregation configuration.
- Analysis execution.
- Correlation result presentation.
- Gemini AI insight generation.

### B. Data Processing Layer

Implemented in `app/data_matching.py`.

Responsibilities:
- Detect common matching key candidates.
- Match records across datasets.
- Handle duplicate matching keys.
- Apply aggregation methods.
- Generate matching diagnostics.
- Prepare valid paired observations.

### C. Statistical Analysis and AI Layer

Implemented primarily in `app/app.py`.

Responsibilities:
- Calculate Pearson correlation coefficients.
- Calculate p-values.
- Classify correlation strength.
- Generate interactive scatter plots.
- Prepare statistical context for Gemini.
- Present AI-generated interpretations.

## 4. Dataset Matching Methods

The application supports three matching methods.

### Automatic Matching

Detects common matching key candidates from both datasets.

Users select a detected key to match records based on shared values.

### Manual Matching

Allows users to select matching columns independently from each dataset.

This method supports different column names representing the same entity.

### Direct Analysis

Pairs records according to their row positions without using a matching key.

This method requires equal row counts and explicit user confirmation that both datasets have corresponding row orders.

## 5. Data Aggregation

Duplicate matching keys may represent multiple records belonging to the same entity.

The application provides configurable aggregation methods:

| Method | Description |
|---|---|
| Sum | Calculates the total value |
| Mean | Calculates the average value |
| Median | Returns the middle value |
| Min | Returns the minimum value |
| Max | Returns the maximum value |
| First | Selects the first value |

Aggregation is applied independently to each dataset when duplicate matching keys exist.

The selected aggregation method can influence the resulting correlation.

## 6. Statistical Analysis

The application currently uses Pearson correlation.

The analysis includes:

- Correlation coefficient.
- P-value.
- Correlation strength classification.
- Statistical significance interpretation.
- Interactive scatter plot.

Pearson correlation measures the strength and direction of a linear relationship between two numerical variables.

A statistically significant correlation does not establish causation.

## 7. Data Validation and Diagnostics

The application implements several validation mechanisms:

- File format validation.
- Empty dataset detection.
- Numeric column detection.
- Identifier exclusion.
- Missing and invalid numeric value handling.
- Infinite value handling.
- Constant variable detection.
- Minimum valid observation requirements.
- Matching diagnostics for matched and unmatched records.

These mechanisms help prevent invalid data from entering statistical calculations.

## 8. AI-Powered Insights

The application integrates Google's Gemini API through the Google Gen AI SDK.

Gemini receives statistical summaries and analysis context, including:

- Selected variables.
- Correlation coefficient and p-value.
- Matching method.
- Aggregation configuration.
- Valid observation count.
- Data quality information.

The AI generates contextual interpretations and recommendations in Indonesian.

The application does not need to send the complete uploaded datasets to Gemini.

AI-generated interpretations should be treated as analytical assistance and reviewed alongside the statistical results.

## 9. Technology Stack

- Python 3.10
- Streamlit
- Pandas
- SciPy
- Plotly
- OpenPyXL
- Google Gemini API

## 10. Testing

The project includes automated tests for the dataset matching module.

Latest recorded testing results:

- Manual functional testing: 31/31 passed.
- Automated unit testing: 11/11 passed.
- Dependency validation: No broken requirements.

Automated tests can be executed using:

```bash
python -m unittest discover -s tests -v
```

## 11. Dataset Information

The application includes synthetic customer datasets generated independently with AI assistance.

These datasets are used for functional testing and application demonstrations.

They do not represent actual customer records or official government statistics.

Refer to `data/README.md` for dataset documentation.

## 12. Project Limitations

- Pearson correlation focuses on linear relationships.
- Matching accuracy depends on the correctness of matching keys or row alignment.
- Aggregation choices influence the resulting analysis.
- Statistical significance does not establish causal relationships.
- AI-generated insights may require human review.
- Gemini functionality requires a valid API key and an available API service.

## 13. Future Development

Potential improvements include:

- Additional correlation methods such as Spearman correlation.
- Expanded statistical diagnostics.
- More flexible data visualization.
- Additional automated tests.
- Enhanced analytical reporting.
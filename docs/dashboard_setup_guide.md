# CogniStream Dashboard Setup Guide

## Project Overview
CogniStream is a developer productivity and cognitive load analytics project.

## Prerequisites
- Python 3.10 or above
- pip package manager
- GitHub repository

## Installation

Install project dependencies:

```bash
pip install -r requirements.txt
```

## Data Preparation

Run the data cleaning module:

```bash
python src/data_cleaning.py
```

## Data Analysis

Run the data analysis module:

```bash
python src/data_analysis.py
```

## Launch Dashboard

Start the Streamlit dashboard:

```bash
streamlit run app.py
```

## Dashboard Features
- Average Productivity Score
- Work Duration Analysis
- Workload-wise Productivity
- Distraction Analysis
- Developer Activity Records
- Filtered Dataset Download

## Note
The current project uses synthetic sample data
for development and testing purposes.

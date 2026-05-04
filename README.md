# Protein-Child-Stunting-in-India

Analysis of child stunting in India and its relationship with protein consumption using DHS (Demographic and Health Survey) data.

## Project Overview

This project analyzes the relationship between protein consumption and child stunting (height-for-age z-score < -2) in India using data from the India Standard DHS survey. The analysis includes data cleaning, descriptive statistics, visualization, and statistical analysis with control variables.

## Requirements & Dependencies

### Python Version
- Python 3.7 or higher

### Required Packages
```bash
pandas>=1.0.0
numpy>=1.18.0
matplotlib>=3.0.0
scipy>=1.4.0
```

### Installation

1. **Install Python packages** (if not already installed):
```bash
pip install pandas numpy matplotlib scipy
```

Or use the requirements file approach:
```bash
pip install -r requirements.txt
```

## Dataset

### Data Source
- **Dataset**: India Standard DHS Survey (IAKR - India Demographic and Health Survey)
- **Files**: Located in `IAKR7EDT/` directory
  - `IAKR7EFL.DTA` - Main Stata data file (required)
  - `IAKR7EFL.DCT` - Data dictionary
  - `IAKR7EFL.DO` - Stata do file with survey information
  - Additional metadata files

### Required Data
The analysis uses the following variables from the DHS dataset:
- `hw70` - Height-for-age z-score
- `v411` - Child given: fortified flour products (1=Yes, 0=No)
- `v414e` - Child given: fish or shellfish (1=Yes, 0=No)
- `v414f` - Child given: pulses (1=Yes, 0=No)
- `v414o` - Child given: nuts and seeds (1=Yes, 0=No)
- `v190` - Wealth index

## Project Structure

```
├── README.md                      # This file
├── IAKR7EDT/                      # DHS survey data directory
│   └── IAKR7EFL.DTA              # Main data file (Stata format)
├── analysis_with_CV.py            # Analysis with control variables
├── final_graphs.py                # Generate final publication-quality graphs
├── relationship_graphs.py         # Exploratory relationship visualizations
├── pulses.py                      # Specific analysis for pulses consumption
├── control_varibles.py            # Control variable definitions
├── Variables_verify.ipynb         # Jupyter notebook for variable verification
├── check.py                       # Data validation checks
├── check_vals.py                  # Check variable values
└── *.png                          # Generated output graphs
```

## How to Run

### 1. **Check Data and Variables**
To verify the dataset is loaded correctly and inspect variable values:
```bash
python check_vals.py
python check.py
```

### 2. **Exploratory Analysis**
View the relationship between protein consumption and stunting:
```bash
python relationship_graphs.py
```

This generates:
- `graph1_final.png` - Stunting rate by protein score
- `graph_bar_controlled.png` - Bar charts with control variables
- Additional visualizations

### 3. **Generate Final Graphs**
Create comprehensive analysis graphs:
```bash
python final_graphs.py
```

This produces:
- `graph_scatter_zscore.png` - Scatter plot of height-for-age z-score vs protein score
- `graph_mean_zscore.png` - Mean z-scores by protein score and wealth
- `graph_variation.png` - Variation analysis plots

### 4. **Analysis with Control Variables**
Run the main analysis accounting for confounding variables:
```bash
python analysis_with_CV.py
```

### 5. **Interactive Analysis**
For exploratory data analysis in a Jupyter notebook:
```bash
jupyter notebook Variables_verify.ipynb
```

## Output Files

The scripts generate the following output visualizations:
- `graph_scatter_zscore.png` - Scatter plot analysis
- `graph_mean_zscore.png` - Mean comparisons
- `graph_bar_controlled.png` - Controlled variable analysis
- `graph_variation.png` - Variation patterns
- `graph1_final.png` - Final stunting by protein score
- Console output with statistical results

## Key Variables

| Variable | Description | Values |
|----------|-------------|--------|
| `hw70` | Height-for-age z-score | Continuous (in units of 0.01) |
| `stunted` | Child is stunted (hw70 < -200) | 0=Not stunted, 1=Stunted |
| `protein_score` | Protein intake composite score | 0-4 (sum of protein foods consumed) |
| `v190` | Wealth index | 1=Poorest to 5=Richest |

## Data Cleaning Notes

The scripts perform the following data cleaning steps:
1. Convert variables to numeric format
2. Handle missing values (8=missing in DHS, replaced with NaN)
3. Drop records with missing height or wealth values
4. Create derived variables (stunting indicator, protein score)
5. Impute missing values for protein foods as 0 (not consumed)

## Quick Start (TL;DR)

```bash
# Install dependencies
pip install pandas numpy matplotlib scipy

# Run basic checks
python check_vals.py

# Generate visualizations
python final_graphs.py
python relationship_graphs.py

# Run full analysis
python analysis_with_CV.py
```

## Notes

- Height-for-age z-scores are stored in units of 0.01 (divide by 100 for actual z-scores)
- The wealth index (`v190`) ranges from 1 (poorest) to 5 (richest)
- Sample size may vary depending on missing data in key variables



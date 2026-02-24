
# Bacteria Habitat Analysis

This project explores where bacteria are commonly found and which environments contain the highest proportion of bacteria that are harmful to humans.

The goal of the analysis is to answer the question:

## Research Question

Which environments contain the highest proportion of bacteria that are harmful to humans?

---

## Dataset

The dataset used in this project was obtained from Kaggle.

It contains information about different bacteria species, their families,
where they are commonly found, and whether they are harmful to humans.

The dataset includes the following columns:

- Name
- Family
- Where Found
- Harmful to Humans

Before the analysis, the dataset was cleaned and standardized.

---

## Data Source

Dataset downloaded from Kaggle.

Source:
[Bacteria Dataset (Kaggle)](https://www.kaggle.com/datasets/kanchana1990/bacteria-dataset/data)
The dataset is used here for educational and exploratory analysis purposes.

---

## Data Cleaning

Steps performed:

- Removed duplicates
- Standardized text formatting
- Converted habitat descriptions to lowercase
- Created broader habitat categories

Categories used in the analysis:

- human
- environment
- animal
- other

---

## Analysis

The analysis compares:

- Number of harmful vs non-harmful bacteria
- Percentage of harmful bacteria in each environment

A cross-tabulation table was used to calculate ratios and percentages.

---

## Results

Key observations:

- Animal-associated bacteria show the highest proportion of harmful species.
- Human-associated bacteria also have a relatively high harmful ratio.
- Environmental bacteria are more diverse but less frequently harmful to humans.

Note: The animal category has a smaller sample size, which may affect interpretation.

---

## Visualizations

Two visualizations were created:

1. Harmful vs Non-Harmful Bacteria by Environment
2. Percentage of Harmful Bacteria by Environment

They are saved in the `figures` folder.

---

### Example Visualization

![Harmful Bacteria Percentage](figures/harmful_percentage_by_environment.png)
![Harmful vs Non-Harmful](figures/harmful_vs_nonharmful_by_environment.png)

---

## Installation

Install the required libraries:

pip install -r requirements.txt

---

## Project Structure

bacteria-analysis
│
├── data
│   ├── bacteria-list-raw.csv
│   └── bacteria-list-clean.csv
│
├── figures
│   ├── harmful_percentage_by_environment.png
│   └── harmful_vs_nonharmful_by_environment.png
│
├── notebooks
│   └── bacteria_analysis.ipynb
│
├── requirements.txt
└── README.md
=======
# bacteria-habitat-analysis
Exploring which environments contain more harmful bacteria.


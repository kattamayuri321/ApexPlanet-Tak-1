Task 1: Data Immersion & Wrangling

Objective

The objective of this project is to gain hands-on experience in data acquisition, data quality assessment, data cleaning, and data transformation. The dataset was analyzed and prepared to create an analysis-ready dataset suitable for further exploration and modeling.



 Dataset Used

Titanic Dataset

The dataset contains passenger information from the Titanic disaster, including demographic details, ticket information, fare details, and survival status.


Project Structure

TASK-1
│
├── dataset
│   └── titanic.csv
│
├── output
│   └── cleaned_titanic.csv
│
├── cleaning.py
├── data_dictionary.md
├── README.md
└── requirements.txt


Data Quality Assessment

The following checks were performed:

* Dataset structure analysis
* Data type inspection
* Missing value identification
* Duplicate record detection
* Outlier analysis using summary statistics

Missing Values Identified

| Column   | Missing Values |
| -------- | -------------- |
| Age      | 177            |
| Cabin    | 687            |
| Embarked | 2              |

Duplicate Records

No duplicate records were found.



Data Cleaning Performed

The following cleaning operations were carried out:

1. Removed duplicate records.
2. Filled missing values in the Age column using the median.
3. Filled missing values in the Embarked column using the mode.
4. Replaced missing values in the Cabin column with "Unknown".
5. Standardized text values in the Sex column.

 Feature Engineering

A new column named Age_Group was created to categorize passengers into:

* Child (0–18 years)
* Young Adult (19–35 years)
* Adult (36–60 years)
* Senior (Above 60 years)

Output

The cleaned dataset was exported as:

```text
output/cleaned_titanic.csv
```

This dataset is analysis-ready and can be used for visualization, statistical analysis, or machine learning tasks.

Technologies Used

* Python
* Pandas
* VS Code

Deliverables

* Data Dictionary
* Data Cleaning Script
* Cleaned Dataset
* Project Documentation

Author

Mayuri Katta

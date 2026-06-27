Titanic Dataset - Data Dictionary

Dataset Overview

The Titanic dataset contains passenger information from the RMS Titanic disaster. The dataset is used to analyze passenger demographics, ticket details, and survival outcomes.

| Column Name | Data Type | Description                                                          |
| ----------- | --------- | -------------------------------------------------------------------- |
| PassengerId | Integer   | Unique identifier assigned to each passenger                         |
| Survived    | Integer   | Survival status (0 = Did Not Survive, 1 = Survived)                  |
| Pclass      | Integer   | Passenger class (1 = First Class, 2 = Second Class, 3 = Third Class) |
| Name        | String    | Full name of the passenger                                           |
| Sex         | String    | Gender of the passenger                                              |
| Age         | Float     | Age of the passenger in years                                        |
| SibSp       | Integer   | Number of siblings/spouses aboard the Titanic                        |
| Parch       | Integer   | Number of parents/children aboard the Titanic                        |
| Ticket      | String    | Ticket number assigned to the passenger                              |
| Fare        | Float     | Passenger fare paid for the ticket                                   |
| Cabin       | String    | Cabin number assigned to the passenger                               |
| Embarked    | String    | Port of embarkation (C = Cherbourg, Q = Queenstown, S = Southampton) |

Data Quality Issues Identified

1. Missing values found in:

   * Age
   * Cabin
   * Embarked

2. No duplicate records were identified.

3. Outlier analysis was performed using summary statistics.

Data Cleaning Actions Performed

1. Missing values in Age were replaced using the median value.
2. Missing values in Embarked were replaced using the mode value.
3. Missing values in Cabin were replaced with "Unknown".
4. Text values in the Sex column were standardized to lowercase.
5. A new feature named Age_Group was created for categorizing passengers into age groups.

Feature Engineering

Age_Group

The Age column was categorized into the following groups:

* Child (0–18 years)
* Young Adult (19–35 years)
* Adult (36–60 years)
* Senior (Above 60 years)

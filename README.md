[README (1).md](https://github.com/user-attachments/files/36748241/README.1.md)
# 🏙️ Gurgaon Real Estate Analysis Using Python

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge)

## 📌 Project Overview

This project performs exploratory data analysis (EDA) on the Gurgaon real estate market to understand property pricing patterns, locality-wise variations, property status, RERA approval and the relationship between property size and price.

## 🎯 Business Objectives

- Identify premium properties and high-priced localities.
- Compare ready-to-move and under-construction property prices.
- Examine the association between RERA approval and pricing.
- Understand pricing across property sizes, configurations and types.
- Identify builder/agent labels with high average listed prices.

## 📂 Dataset Overview

| Metric | Value |
|---|---:|
| Raw records | 19,515 |
| Cleaned records | 14,223 |
| Duplicate records removed | 5,292 |
| Columns | 12 |
| Business questions | 10 |
| Visualizations | 2 |

The dataset contains price, status, area, rate per square foot, property description (`Property Type`), locality, builder name, RERA approval, BHK count, society, company name and flat type.

Dataset source and collection date were not supplied.

## 🛠️ Tools and Technologies

- **Python:** Analysis and scripting
- **Pandas:** Data cleaning, aggregation and manipulation
- **NumPy:** Imported numerical computing library
- **Matplotlib:** Chart creation and export
- **Seaborn:** Statistical visualization

## 🧹 Data Cleaning and Preprocessing

1. Loaded the CSV dataset using Pandas.
2. Standardized column names to lowercase with underscores.
3. Removed duplicate records before and after normalization.
4. Removed commas from numeric fields and converted them to numeric data types.
5. Standardized property status and flat type.
6. Converted RERA approval labels to Boolean values.

## 🔍 Business Questions Explored

1. Which property is the most expensive?
2. Which locality has the highest average price?
3. Which locality has the highest average rate per square foot?
4. Are ready-to-move properties more expensive than under-construction properties?
5. Do RERA-approved properties have higher average prices?
6. How is property area associated with price?
7. Which BHK configuration is the most expensive on average?
8. Which property type is the most expensive on average?
9. Which builder/agent labels have the highest average prices?
10. Are larger properties always more expensive per square foot?

## 📊 Data Visualizations

### 1. Property Area vs. Price

![Property Area vs Price](impact_of_area_on_property_price.png)

A scatter plot showing the relationship between property area and price, categorized by property status.

### 2. Average Rate per Square Foot vs. Area

![Average Rate per Sqft vs Area](average_rate_per_sqft_vs_area.png)

A line chart comparing average rates per square foot across property sizes. Extreme area values compress the main distribution in both charts.

## 💡 Key Findings

- **Most expensive property:** A 6 BHK apartment in DLF Camellias, Sector 42, listed at ₹122.63 crore.
- **Highest average property price locality:** Baliawas.
- **Highest average rate per square foot locality:** Sector 42.
- **Property status:** Ready-to-move properties average ₹4.15 crore, compared with ₹3.96 crore for under-construction properties.
- **RERA approval:** Approved listings average ₹3.86 crore, compared with ₹4.08 crore for non-approved listings. This is an unadjusted comparison, not a causal conclusion.
- **Flat type:** Penthouses have the highest average price at approximately ₹13.78 crore.
- **Property description:** 6 BHK Apartment in DLF Camellias has the highest average price among the detailed property descriptions.
- **Builder/agent ranking:** Harish has the highest average price at ₹22.11 crore among the builder-name labels.
- **Additional BHK validation:** Grouping by `bhk_count` identifies 7 BHK as the highest average priced configuration (₹21.93 crore; 16 records). This calculation is not yet included in the original script.

## 📈 Business Applications

- Compare locality-level prices when researching property purchases.
- Benchmark listed prices by property size and status.
- Explore premium property segments and pricing differences.
- Investigate unusual listings before making market comparisons.

## ⚠️ Limitations and Future Improvements

- Extreme area values (up to 958,320 sqft) affect chart readability and require validation.
- The original script groups Question 7 by `flat_type` instead of `bhk_count`.
- Question 8 groups by detailed property description rather than broad flat type.
- Group averages do not control for locality, size or sample count and cannot establish causation or consistent pricing behavior.
- Future improvements include outlier analysis, sample-size-aware rankings and additional visualizations.

## 📁 Repository Structure

```text
gurgaon-real-estate-analysis-python/
├── data.csv
├── main.py
├── average_rate_per_sqft_vs_area.png
├── impact_of_area_on_property_price.png
├── requirements.txt
└── README.md
```

## 🚀 How to Run

```bash
git clone https://github.com/aaditya-data/gurgaon-real-estate-analysis-python.git
cd gurgaon-real-estate-analysis-python
pip install -r requirements.txt
python main.py
```

The script prints analysis results and generates two PNG charts in the project directory. Close each displayed chart to continue execution.

## 👨‍💻 Author

**Aaditya Prasad**

- GitHub: [aaditya-data](https://github.com/aaditya-data)
- Portfolio: [aadityaprasad.me](https://aadityaprasad.me)

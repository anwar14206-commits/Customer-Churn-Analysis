# Customer Churn Analysis

## Project Overview

Customer Churn Analysis is a data analytics project that identifies customers who leave a telecom service and examines the factors associated with customer churn.

The main objective is to calculate the overall churn rate, compare customer churn across different categories, identify the strongest churn patterns, and recommend practical strategies to improve customer retention.

## Dataset

- **Dataset:** Telecom Customer Dataset
- **Source:** Dataset provided with the project task.
- **Total Records:** 7,043 customers
- **Total Columns:** 17
- **Target Variable:** `churn`

The dataset contains customer information such as tenure, contract type, payment method, monthly charges, internet services and churn status.

## Technologies Used

- Python
- Pandas
- Matplotlib
- VS Code
- GitHub

## Project Workflow

1. Loaded the telecom customer dataset using Pandas.
2. Inspected the dataset structure and missing values.
3. Prepared the churn column for numerical analysis.
4. Calculated the overall churn and retention rates.
5. Compared churn across four important factors:
   - Contract Type
   - Customer Tenure
   - Payment Method
   - Monthly Charges
6. Created charts to visualize the major differences.
7. Identified the three strongest churn factors.
8. Developed practical customer retention recommendations.

## Overall Churn Analysis

| Metric | Result |
|---|---:|
| Total Customers | 7,043 |
| Churned Customers | 1,855 |
| Retained Customers | 5,188 |
| Overall Churn Rate | 26.34% |
| Retention Rate | 73.66% |

## Customer Churn Analysis

### 1. Churn by Contract Type

| Contract Type | Churn Rate |
|---|---:|
| Month-to-month | 41.92% |
| One year | 9.38% |
| Two year | 3.76% |

**Finding:** Month-to-month customers have the highest churn rate.

### 2. Churn by Customer Tenure

| Tenure Group | Churn Rate |
|---|---:|
| 0–12 Months | 42.75% |
| 13–24 Months | 29.51% |
| 25–48 Months | 16.01% |
| 49–72 Months | 8.05% |

**Finding:** Customers in their first year are more likely to leave.

### 3. Churn by Payment Method

| Payment Method | Churn Rate |
|---|---:|
| Card (auto) | 22.86% |
| Cash at store | 29.69% |
| Net banking (manual) | 30.95% |
| UPI AutoPay | 22.36% |

**Finding:** Net banking (manual) customers have the highest churn rate among the payment groups.

### 4. Churn by Monthly Charges

| Monthly Charges | Churn Rate |
|---|---:|
| ₹0–500 | 10.26% |
| ₹501–1,000 | 29.09% |
| Above ₹1,000 | 37.61% |

**Finding:** Customers paying above ₹1,000 per month have the highest churn rate.

## Three Strongest Churn Factors

The following factors have the largest differences between their highest and lowest churn groups.

| Factor | Highest Churn | Lowest Churn | Difference |
|---|---:|---:|---:|
| Contract Type | 41.92% | 3.76% | 38.16 percentage points |
| Customer Tenure | 42.75% | 8.05% | 34.70 percentage points |
| Monthly Charges | 37.61% | 10.26% | 27.35 percentage points |

## Business Recommendations

### 1. Encourage Long-Term Contracts

Month-to-month customers have a churn rate of 41.92%, compared with 3.76% for two-year contract customers.

**Recommendation:** Provide loyalty rewards, discounts and additional benefits to encourage customers to choose longer-term contracts.

### 2. Improve Early Customer Experience

Customers with 0–12 months of tenure have a churn rate of 42.75%.

**Recommendation:** Introduce customer onboarding programmes, follow-up calls, responsive support and special offers during the first year.

### 3. Review Monthly Pricing

Customers paying above ₹1,000 have a churn rate of 37.61%, compared with 10.26% among customers paying ₹0–500.

**Recommendation:** Introduce affordable packages, transparent billing and value-based discounts to improve customer satisfaction.

## Project Outputs

The project generates:

- Cleaned customer dataset.
- Contract churn comparison.
- Tenure churn comparison.
- Payment method churn comparison.
- Monthly charges comparison.
- Three churn factor summary.
- Three visualization charts.
- Final analysis report.

## Conclusion

The analysis shows an overall customer churn rate of 26.34%.

Contract type, customer tenure and monthly charges show the largest differences in churn rates.

Businesses can use these findings to improve customer onboarding, encourage long-term contracts and review pricing strategies.

The findings represent observed associations and do not establish direct causes of customer churn.

## Author

**Anwar Hussain**

Data Analytics Project – Customer Churn Analysis
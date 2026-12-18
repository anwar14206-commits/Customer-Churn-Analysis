
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("telecom_customers.csv")

output_dir = Path("churn_outputs")
output_dir.mkdir(exist_ok=True)

# Clean text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# Convert churn into numbers
df["churned"] = (df["churn"] == "Yes").astype(int)

print("Dataset shape:", df.shape)
print("\nMissing values:")
print(df.isnull().sum())

# ==========================================
# 2. OVERALL CHURN RATE
# ==========================================

total_customers = len(df)
churned = df["churned"].sum()
retained = total_customers - churned

churn_rate = churned / total_customers * 100
retention_rate = retained / total_customers * 100

print("\nOVERALL CHURN ANALYSIS")
print("----------------------")
print("Total customers:", total_customers)
print("Churned customers:", churned)
print("Retained customers:", retained)
print(f"Churn rate: {churn_rate:.2f}%")
print(f"Retention rate: {retention_rate:.2f}%")

# ==========================================
# 3. TENURE GROUP
# ==========================================

df["tenure_group"] = pd.cut(
    df["tenure_months"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12 Months", "13-24 Months",
            "25-48 Months", "49-72 Months"]
)

# ==========================================
# 4. MONTHLY CHARGES GROUP
# ==========================================

df["monthly_charges_band"] = pd.cut(
    df["monthly_charges_inr"],
    bins=[0, 500, 1000, float("inf")],
    labels=["₹0-500", "₹501-1000", "Above ₹1000"],
    include_lowest=True
)

# ==========================================
# 5. CHURN COMPARISON
# ==========================================

def churn_analysis(column):

    result = df.groupby(
        column,
        observed=False
    ).agg(
        Customers=("churned", "count"),
        Churned=("churned", "sum"),
        Churn_Rate=("churned", "mean")
    )

    result["Churn_Rate"] = (
        result["Churn_Rate"] * 100
    ).round(2)

    return result.reset_index()


contract_result = churn_analysis("contract")

tenure_result = churn_analysis("tenure_group")

payment_result = churn_analysis("payment_method")

charges_result = churn_analysis("monthly_charges_band")


print("\nCHURN BY CONTRACT")
print(contract_result.to_string(index=False))

print("\nCHURN BY TENURE")
print(tenure_result.to_string(index=False))

print("\nCHURN BY PAYMENT METHOD")
print(payment_result.to_string(index=False))

print("\nCHURN BY MONTHLY CHARGES")
print(charges_result.to_string(index=False))

# Save comparison tables

contract_result.to_csv(
    output_dir / "contract_analysis.csv", index=False
)

tenure_result.to_csv(
    output_dir / "tenure_analysis.csv", index=False
)

payment_result.to_csv(
    output_dir / "payment_analysis.csv", index=False
)

charges_result.to_csv(
    output_dir / "monthly_charges_analysis.csv", index=False
)

# ==========================================
# 6. VISUALIZATION FUNCTION
# ==========================================

def create_chart(data, category, title, filename):

    data = data.dropna(subset=["Churn_Rate"])

    plt.figure(figsize=(9, 5))

    bars = plt.bar(
        data[category].astype(str),
        data["Churn_Rate"]
    )

    plt.title(title)
    plt.xlabel(category.replace("_", " ").title())
    plt.ylabel("Churn Rate (%)")

    plt.xticks(rotation=20, ha="right")

    plt.ylim(
        0,
        data["Churn_Rate"].max() * 1.2
    )

    plt.grid(axis="y", linestyle="--", alpha=0.4)

    for bar in bars:

        height = bar.get_height()

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f"{height:.1f}%",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    plt.savefig(
        output_dir / filename,
        dpi=300
    )

    plt.show()
    plt.close()


# ==========================================
# 7. CREATE FOUR CHARTS
# ==========================================

create_chart(
    contract_result,
    "contract",
    "Customer Churn Rate by Contract Type",
    "01_contract_churn.png"
)

create_chart(
    tenure_result,
    "tenure_group",
    "Customer Churn Rate by Tenure Group",
    "02_tenure_churn.png"
)

create_chart(
    payment_result,
    "payment_method",
    "Customer Churn Rate by Payment Method",
    "03_payment_churn.png"
)

create_chart(
    charges_result,
    "monthly_charges_band",
    "Customer Churn Rate by Monthly Charges",
    "04_monthly_charges_churn.png"
)

# ==========================================
# 8. IDENTIFY TOP THREE CHURN FACTORS
# ==========================================

factor_tables = {
    "Contract": (contract_result, "contract"),
    "Tenure": (tenure_result, "tenure_group"),
    "Payment Method": (payment_result, "payment_method"),
    "Monthly Charges": (
        charges_result, "monthly_charges_band"
    )
}

factor_results = []

for factor, (table, category) in factor_tables.items():

    valid = table.dropna(subset=["Churn_Rate"])

    highest = valid.loc[
        valid["Churn_Rate"].idxmax()
    ]

    lowest = valid.loc[
        valid["Churn_Rate"].idxmin()
    ]

    difference = (
        highest["Churn_Rate"] -
        lowest["Churn_Rate"]
    )

    factor_results.append({
        "Factor": factor,
        "Highest_Churn_Group": str(highest[category]),
        "Highest_Churn_Rate": highest["Churn_Rate"],
        "Lowest_Churn_Group": str(lowest[category]),
        "Lowest_Churn_Rate": lowest["Churn_Rate"],
        "Difference": round(difference, 2)
    })


factor_summary = pd.DataFrame(factor_results)

factor_summary = factor_summary.sort_values(
    "Difference", ascending=False
)

top_three = factor_summary.head(3)

print("\nTOP THREE STRONGEST CHURN FACTORS")
print(top_three.to_string(index=False))

top_three.to_csv(
    output_dir / "top_three_factors.csv",
    index=False
)

# ==========================================
# 9. RECOMMENDATIONS
# ==========================================

recommendations = {
    "Contract":
        "Encourage month-to-month customers to choose "
        "longer contracts through loyalty rewards, "
        "discounts and additional benefits.",

    "Tenure":
        "Introduce special onboarding support, "
        "follow-up calls and early-customer loyalty "
        "offers during the first 12 months.",

    "Monthly Charges":
        "Review expensive plans, offer suitable lower-cost "
        "packages and provide transparent billing.",

    "Payment Method":
        "Encourage convenient automatic payment methods "
        "and investigate difficulties with manual payments."
}

print("\nCUSTOMER RETENTION RECOMMENDATIONS")

for i, (_, row) in enumerate(
    top_three.iterrows(), start=1
):

    factor = row["Factor"]

    print(f"\n{i}. {factor}")

    print(
        f"Finding: {row['Highest_Churn_Group']} "
        f"has {row['Highest_Churn_Rate']:.2f}% churn, "
        f"while {row['Lowest_Churn_Group']} has "
        f"{row['Lowest_Churn_Rate']:.2f}%."
    )

    print("Recommendation:", recommendations[factor])


# ==========================================
# 10. GENERATE FINAL REPORT
# ==========================================

report = f"""
CUSTOMER CHURN ANALYSIS REPORT
=====================================

DATASET SOURCE
Task-provided telecom_customers.csv
Supplied with the project files.
Data dictionary supplied with the project.

OVERALL CHURN ANALYSIS

Total customers: {total_customers}
Churned customers: {churned}
Retained customers: {retained}

Overall churn rate: {churn_rate:.2f}%
Retention rate: {retention_rate:.2f}%


TOP THREE CHURN FACTORS
"""

for i, (_, row) in enumerate(
    top_three.iterrows(), start=1
):

    factor = row["Factor"]

    report += f"""

{i}. {factor}

Highest churn group: {row['Highest_Churn_Group']}
Highest churn rate: {row['Highest_Churn_Rate']}%

Lowest churn group: {row['Lowest_Churn_Group']}
Lowest churn rate: {row['Lowest_Churn_Rate']}%

Difference: {row['Difference']} percentage points

Recommendation:
{recommendations[factor]}

"""


report += """
CONCLUSION

The analysis shows that contract type, customer tenure
and monthly charges have the largest differences in
customer churn rates.

The company should focus on improving early customer
experience, encouraging longer contracts and reviewing
higher-priced plans.

These findings show associations between customer
characteristics and churn, not proven causes.
"""

with open(
    output_dir / "final_churn_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write(report)

print("\n=====================================")
print("CUSTOMER CHURN ANALYSIS COMPLETED!")
print("=====================================")
print("All charts, tables and reports saved in churn_outputs.")

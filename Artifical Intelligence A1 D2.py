# Artificial Intelligence Rule Based Program Assessment
# Algorithm 2: Monthly Income, Spending, and Savings Rate Rule Evaluation
#The program has been supported with the use of Gemini AI. The program has been written all by the student and has been put through AI for suggestions, disctionary and clean up

print("Welcome to the Credit Risk Assessment.\n")

# Dataset modeled on monthly cash-flow records
dataset = [
    {"id": "REC-01", "monthly_income": 3500.0, "monthly_spending": 2500.0},
    {"id": "REC-02", "monthly_income": 5000.0, "monthly_spending": 4500.0},
    {"id": "REC-03", "monthly_income": 10000.0, "monthly_spending": 5000.0},
    {"id": "REC-04", "monthly_income": 4000.0, "monthly_spending": 4600.0},
    {"id": "REC-05", "monthly_income": 0.0, "monthly_spending": 1200.0},
]

for record in dataset:
    try:
        user = float(record["monthly_income"])        # Monthly income for calculation
        userspend = float(record["monthly_spending"])  # Monthly spending for savings calculation

        if user <= 0:
            print(f"[{record['id']}] Invalid monthly income ({user:.2f}): cannot calculate savings percentage.\n")
            continue

        final = user - userspend                # Remaining balance at the end of the month
        savings = (final / user) * 100          # Savings percentage relative to income

        # Explicit rule-based cash-flow risk tiers
        if final < 0:
            risk_tier = "High Credit Risk (Monthly Deficit)"
        elif savings < 15:
            risk_tier = "High-Medium Credit Risk"
        elif savings < 30:
            risk_tier = "Medium Credit Risk"
        elif savings < 50:
            risk_tier = "Low-Medium Credit Risk"
        else:
            risk_tier = "Low Credit Risk"

        print(
            f"[{record['id']}] Total money after the month: {final:.2f} | "
            f"Saving: {savings:.2f}% of income | Assessment: {risk_tier}\n"
        )

    except (ValueError, TypeError):
        print(f"[{record.get('id', 'Unknown')}] Please Enter Income and Spending Numbers Only\n")

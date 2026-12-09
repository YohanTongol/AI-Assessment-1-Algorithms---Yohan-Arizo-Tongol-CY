# Artificial Intelligence Credit Risk Management Rule Based Assessment
#The program has been supported with the use of Gemini AI. The program has been written all by the student and has been put through AI for suggestions, disctionary and clean up


#Dataset to use for automatic program comparison
dataset = [
    [1, 3500.0, 2500.0, 28.57],
    [2, 5000.0, 4500.0, 10.0],
    [3, 10000.0, 5000.0, 50.0],
    [4, 4000.0, 4600.0, -15.0],
    [5, 6000.0, 1200.0, 105.0]
]


print("Artificial Intelligence Rule Based Credit Risk Management")
#if else statements to make the"rules" of the program for it to output.
def rules(applicant_id, monthly_income, monthly_spending, credit):
    balance = monthly_income - monthly_spending
    if credit < 1 or credit > 100:
        print("Applicant", applicant_id, "| Balance:", balance, "| Score:", credit, "-> Out of range (1-100)")
    elif credit >= 1 and credit <= 15:
        print("Applicant", applicant_id, "| Balance:", balance, "| Score:", credit, "-> Low Credit Risk")
    elif credit >= 16 and credit <= 35:
        print("Applicant", applicant_id, "| Balance:", balance, "| Score:", credit, "-> Low Medium Credit Risk")
    elif credit >= 36 and credit <= 55:
        print("Applicant", applicant_id, "| Balance:", balance, "| Score:", credit, "-> Medium Credit Risk")
    elif credit >= 56 and credit <= 75:
        print("Applicant", applicant_id, "| Balance:", balance, "| Score:", credit, "-> High Medium Credit Risk")
    elif credit >= 76 and credit <= 100:
        print("Applicant", applicant_id, "| Balance:", balance, "| Score:", credit, "-> High Credit Risk")
    else:
        print("Applicant", applicant_id, "| Score:", credit, "-> Number is too high/low")

for row in dataset:
    applicant_id = row[0]
    monthly_income = row[1]
    monthly_spending = row[2]
    credit = row[3]
    rules(applicant_id, monthly_income, monthly_spending, credit)

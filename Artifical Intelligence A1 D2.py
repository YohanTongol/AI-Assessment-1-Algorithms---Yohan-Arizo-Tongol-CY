#Artificial Intelligence Rule Based Program Assessment
#Dataset 2

try:
    print("Welcome to the Credit Risk Assessment.\n")
    user = float(input("Please Enter Monthly Income: ")) #Grabs user monthly income for calculation
    userspend=float(input("Please Enter Monthly Spending: ")) #Grabs user monthly spending for savings/rating calculation

    final =  user - userspend #Final calculations for money at the end of the month
    savings = (final/user)*100 #Calculates saving percentage

    #Calculations are all below
    if final <0:
        print(f"Total money after the month:{final} \nYou are saving {savings} % of your money")
    elif savings < 15:
        print(f"Total money after the month:{final} \nYou are saving {savings} % of your money")
    elif savings <30:
        print(f"Total money after the month:{final} \nYou are saving {savings} % of your money")
    elif savings < 50:
        print(f"Total money after the month:{final} \nYou are saving {savings} % of your money")
    else:
        print(f"Total money after the month:{final} \nYou are saving {savings}% of your money")

except ValueError:
    print("Please Enter Income and Spending Numbers Only")


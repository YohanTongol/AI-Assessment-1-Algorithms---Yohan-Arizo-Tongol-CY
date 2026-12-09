#Artificial Intelligence Credit Risk Management Rule Based Assessment

#Dataset 1

#Gathering Data

print("Artificial Intelligence Rule Based Credit Risk Management")
credit = int(input("Please Enter THe Credit Percent 0-100\n"))

#Rules and if else statements calculating which type of risk comes out of your risk percentage

def rules(credit): 
 if credit >= 1 and credit <= 15:
    print("Low Credit Risk")
    
 elif credit >=16 and credit <=35:
    print("Low Medium Credit Risk")
    
 elif credit >=36 and credit <=55:
     print("Medium Credit Risk")
     
 elif credit >= 56 and credit <=75:
     print("High Medium Credit Risk")
     
 elif credit >= 76 and credit <=100:
     print("High Credit Risk")
     
 else:
    print("Number is too high/low")

#Guiding The Rule

rules(credit)
while credit < 1 or credit > 100:
 credit = int(input("Please Enter THe Credit Percent 0-100\n"))
 rules(credit)


'''
while credit > 100 and credit <0:
    credit
  '''  
'''
if credit >= 100:
    print("This is more than 100")
''' 
#Class is a template of an object or blueprint
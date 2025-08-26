# Take input of number of units consumed from the user
units = int(input(" Please enter Number of Units you Consumed : "))
# Check conditions of units consumed
# Then calculate amount and surcharge accordingly
# surcharge is the tax value

# Check for units less than 50
if(units<50):
    amount = units * 2.60
    supercharge = 25

# Check for units less than or equal to 100
elif(units<=100):
    amount = 130 + ((units - 100)) * 3.25
    supercharge = 35

# Check for units less than or equal to 200
elif(units<=200):
    amount = 130 + 162.50 + 526 + ((units - 200)) * 8.45
    supercharge = 45
#Calculate and display the total electricity bill
# total amount = amount + supercharge
total = amount + supercharge 
print ("\nElectricity Bill = %.2f" %total)
##input we need from the user
#total rent
#total food ordered for snacking
#electricity units spend
#charge per unit
#persons living in room/flat



##output
#total amount you have to pay is 

rent = int(input("enter your hostel/flat rent : "))
food = int(input("enter the amount of food orsdered : "))
electricity_spend = int(input("enter the total of electricity spend : "))
charge_per_unit = int(input("enter the charge per unit : "))
persons = int(input("enter the number of persons living in room/flat : "))

total_bill = electricity_spend * charge_per_unit

output = (food +rent + total_bill) / persons

print("each person will pay : ", output)





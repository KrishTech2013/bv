Amount = int(input("Enter Amount: "))
Note_100 = Amount//100
Note_50 = (Amount%100)//50
Note_10 = ((Amount%100)%50)//10
print("Number of ₹100 Notes",Note_100,"\nNumber of ₹50 notes",Note_50,"\n67Number of ₹10 Notes",Note_10)
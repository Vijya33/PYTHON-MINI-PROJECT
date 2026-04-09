#  WELCOME TO " EXPENSE TRACKER...."
listOfExpenses = [] # list of all expenses....in form of dictionary....
print("    WELCOME TO EXPENSE TRAKER :)    ")

while True:
    print("=====MENU=====")
    print("1.Add Expense")
    print("2.View All Expenses")
    print("3.View Total of Expenses")
    print("4.Exit")

    choice = int(input("Please Enter Your Choice : "))


# ADD EXPENSE...
    if(choice ==1):
        date = input(" Enter the Date of Expense : ")    
        category = input(" Enter the category of Expense(food,travel,makeup,books) : ")    
        description = input(" Enter the description of Expense : ")    
        amount = float(input(" Enter the amount of Expense : "))   


        expense = {
            "date" : date,
            "category" : category,
            "description" : description,
            "amount" : amount

        }  

        listOfExpenses.append(expense)  
        print("EXPENSES ADDED SUCESSFULLY.....___ :)")

#  2.View All Expenses....      
    elif(choice==2):
        if(len(listOfExpenses)==0):
            print(" NO EXPENSES ADDED..... ")
        else:
            print("======YOUR ALL EXPENSES=====")  
            count = 1
            for EachExpenses in listOfExpenses:
                print(f"expenses1{count} -> {EachExpenses["date"]},{EachExpenses["category"]},{EachExpenses["description"]},{EachExpenses["amount"]}")  
                count = count + 1

# 3.view total spending....
    elif(choice==3):
        total = 0
        for EachExpenses in listOfExpenses:
            total = total + EachExpenses["amount"]  

        print("\n TOTAL EXPENSES = ", total )

# 4. IF CHOICE = 4 : THEN EXIT....
    elif(choice==4):
        print("THANKYOU FOR YOUR COORDINATION....")
        
        break  
    

    else:
        print("INVALID CHOICE....\n PLEASE SELECT GIVEN CHOICES....") 
        break                     
    
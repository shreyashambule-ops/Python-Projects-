Stock={}
#Main Menu Display
while True:
    print("\nStock Management System")
    print("1. Add Stock")
    print("2. View Stock")
    print("3. Check Stock")
    print("4. Remove Stock")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")


    #Adding Stock
    if choice == "1":
        name= input("Enter stock name: ")
        quantity = int(input("Enter stock quantity: "))
        Stock[name] = quantity
        print(f"Stock {name} added successfully.")
    #View Stock
    elif choice == "2":
        if not Stock:
            print("No stock found.")
        else:
            print("Stock List:")
            for name, quantity in Stock.items():
                print(f"Name: {name}, Quantity: {quantity}")
    #checking stock
    elif choice == "3":
        name = input("Enter stock name to check: ")
        if name in Stock:
            print(f"Stock {name} has quantity: {Stock[name]}")
        else:
            print(f"Stock {name} not found.")
    #removing stock
    elif choice == "4":
        name= input("Enter stock name to remove: ")
        quantity = int(input("Enter stock quantity to remove: "))
        if name in Stock:
            if Stock[name]>=quantity:
                Stock[name] -= quantity
                print(f"Stock {name} removed successfully.")
            elif Stock[name] == 0:
                print(f"Stock {name} is already empty.")
            else: 
                print(f"Invalid quantity for stock {name}.")

              

        
    elif choice == "5":
        print("Exiting the program.")
        break  

    else:
        print("Invalid choice. Please try again.")

                    
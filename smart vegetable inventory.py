print("\n=============SMART VEGETABLE SHOP=============")
#OWNER DETAILS
OWNER = {"username": "vicky", "password": "vicky123"}
#Dynamic USERS
USERS = {}
# Initial inventory
vegetables = ['Brinjal', 'Tomato', 'Potato', 'Onion', 'Chillis']
quantity = [30, 25, 20, 15, 10]
price = [100, 90, 80, 70, 60]

# Carts
cart = []   # Current user cart
all_users = []  # Store past users carts for owner report

while True:
    print("\nSelect role:")
    print("1. Owner")
    print("2. User")
    print("3. Exit")
    choice = int(input("Enter choice: "))

    # ---------------- OWNER SECTION -----------------
    if choice == 1:
        u = input("Owner username: ")
        p = input("Owner password: ")
        if u == OWNER["username"] and p == OWNER["password"]:
            print("\n Owner Login Successful")
            while True:
                print("\n--- OWNER SECTION ---")
                print("1. Add items to inventory")
                print("2. Remove item from inventory")
                print("3. Update item (price/quantity)")
                print("4. View inventory")
                print("5. View user details")
                print("6. View report")
                print("7. logout")
                ch = int(input("Enter choice: "))

                if ch == 1:
                    item = input("Enter new vegetable name: ")
                    if item in vegetables:
                        print("vegetable already exists")
                    else:
                        q = int(input("Enter quantity: "))
                        p = int(input("Enter price: "))
                        vegetables.append(item)
                        quantity.append(q)
                        price.append(p)
                        print(item, "added to inventory")

                elif ch == 2:
                    item = input("Enter vegetable to remove: ")
                    if item in vegetables:
                        idx = vegetables.index(item)
                        vegetables.pop(idx)
                        quantity.pop(idx)
                        price.pop(idx)
                        print(item, "removed")
                    else:
                        print("vegetables not found")

                elif ch == 3:
                    item = input("Enter vegetable to update: ")
                    if item in vegetables:
                        idx = vegetables.index(item)
                        print("1. Update price\n2. Update quantity")
                        sub = int(input("Enter choice: "))
                        if sub == 1:
                            p = int(input("Enter new price: "))
                            price[idx] = p
                        elif sub == 2:
                            q = int(input("Enter new quantity: "))
                            quantity[idx] = q
                        print(item, "updated successfully")
                    else:
                        print("vegetables not found")

                elif ch == 4:
                    print("\n--- INVENTORY ---")
                    for i in range(len(vegetables)):
                        print(f"{vegetables[i]} - Qty: {quantity[i]} - Price: {price[i]}")

                elif ch == 5:
                    print("\n--- USER DETAILS ---")
                    for user_cart in all_users:
                        print(user_cart)

                elif ch == 6:
                    print("\n--- REPORT ---")
                    total_revenue = 0
                    for user_cart in all_users:
                        for i in user_cart:
                            total_revenue += i[2]
                    print("Total Revenue:", total_revenue)

                elif ch == 7:
                    break
        else:
            print(" Invalid Owner Credentials")
# ---------------- USER SECTION -----------------
    elif choice == 2:
        while True:
            print("\n--- USER LOGIN ---")
            print("1. Login")
            print("2. Register")
            print("3. Back")
            ch = int(input("Enter choice: "))
            # REGISTER
            if ch == 2:
                username = input("Create username: ")
                if username in USERS:
                    print("Username already exists")
                else:
                    password = input("Create password: ")
                    USERS[username] = password
                    print(" Registration successful")

            # LOGIN
            elif ch == 1:
                u = input("Username: ")
                p = input("Password: ")
        
                if u in USERS and USERS[u] == p:
                    print(f"\n Welcome {u}")
                    cart = []   # new user cart

                    while True:
                        print("\n--- USER SECTION ---")
                        for i in range(len(vegetables)):
                            print(f"{vegetables[i]} - Qty: {quantity[i]} - Price: {price[i]}")

                        print("\n1. Add cart")
                        print("2. Remove cart")
                        print("3. Modify cart")
                        print("4. View cart")
                        print("5. Billing")
                        print("6. Logout")
                        ch = int(input("Enter choice: "))

                        # -------- ADD CART --------
                        if ch == 1:
                            vegetable = input("Enter vegetable name: ")
                            if vegetable in vegetables:
                                q = int(input("Enter quantity: "))
                                idx = vegetables.index(vegetable)

                                if q <= quantity[idx]:
                                    cost = price[idx] * q
                                    cart.append([vegetable, q, cost])
                                    print(" Vegetable added to cart")
                                else:
                                    print(" Quantity not available")
                            else:
                                print(" Vegetable not available")

                        # -------- REMOVE CART --------
                        elif ch == 2:
                            veg = input("Enter vegetable to remove: ")
                            for item in cart:
                                if item[0] == veg:
                                    cart.remove(item)
                                    print(" Vegetable removed")
                                    break
                            else:
                                print(" Vegetable not in cart")

                        # -------- MODIFY CART --------
                        elif ch == 3:
                            veg = input("Enter vegetable to modify: ")
                            for item in cart:
                                if item[0] == veg:
                                    new_q = int(input("Enter new quantity: "))
                                    idx = vegetables.index(veg)

                                    if new_q <= quantity[idx]:
                                        item[1] = new_q
                                        item[2] = price[idx] * new_q
                                        print(" Cart updated")
                                    else:
                                        print(" Quantity not available")
                                    break
                            else:
                                print(" Vegetable not in cart")

                        # -------- VIEW CART --------
                        elif ch == 4:
                            print("\n--- YOUR CART ---")
                            for item in cart:
                                print(item)
                            print("-" * 25)

                        # -------- BILLING --------
                        elif ch == 5:
                            total = 0
                            print("\n--- BILLING ---")
                            print("Vegetable   Qty   Price")

                            for item in cart:
                                veg, qty, cost = item
                                print(f"{veg}     {qty}     {cost}")
                                total += cost

                                idx = vegetables.index(veg)
                                quantity[idx] -= qty

                            print("-" * 25)
                            print("Total Bill:", total)

                            all_users.append(cart[:])
                            cart.clear()

                        # -------- LOGOUT --------
                        elif ch == 6:
                            print(" Logout successful")
                            break

                else:
                    print(" Invalid User Credentials")
            elif ch == 3:
                break
    elif choice == 3:
        print("Thank you for using the system")
        break
                
                   

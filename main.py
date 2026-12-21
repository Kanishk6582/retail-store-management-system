import getpass
import sys
users = {
    "admin": {
        "password": "admin123",
        "role": "admin",
        "status": "active"
    },
    "cashier": {
        "password": "cash123",
        "role": "cashier",
        "status": "active"
    },
    "employee": {
        "password": "emp123",
        "role": "cashier",
        "status": "blocked"
    }
}
attempts=3
remattempts=attempts
is_authenticated=False

print("Initial attempts:",attempts)
while remattempts>0:
    
    username=input("Enter username:").lower().strip()
    password=getpass.getpass("Enter password")
    
    if not username or not password:
        print("Fields cannot be empty")
        print("Remaining attempts:",remattempts)
        continue
    elif username not in users or password != users[username]["password"]:
        print("Incorrect credentials")
        remattempts-=1
        print("Remaining attempts:",remattempts)
        continue
    elif users[username]["status"]=="blocked":
        print("Access Denied \n Session Terminated")
        break
    else:
        is_authenticated=True
        print("Login Sucessful!!")
        print("Welcome",username)
        print("Role:",users[username]["role"])
        break
if remattempts==0:
        print("Account Locked!")
        print("Session Terminated")
inventory = {
    "P101": {"name": "Rice", "price": 60, "stock": 25},
    "P102": {"name": "Sugar", "price": 45, "stock": 3},
    "P103": {"name": "Oil", "price": 150, "stock": 10},
    "P104": {"name": "Salt", "price": 20, "stock": 2}
}
next_id=105

while is_authenticated:
    
    print("Welcome",users[username]["role"])
    print("1.View Inventory")
    print("2.Add Product")
    print("0.Exit")
    
    try:
        choice=int(input("Enter your choice:"))
    except ValueError:
        print("Invalid input")
        continue
    if choice==1:
        if not inventory:
            print("Inventory is empty.....")
            continue
        print("="*40)
        print("INVENTORY".center(40))
        print("="*40)
        print(f"{'ID':<8}{'Name':<12}{'Price':<10}{'Stock':<6}")

        for pid, details in inventory.items():
            print(f"{pid:<8}{details['name']:<12}{details['price']:<10}{details['stock']:<6}")
        
        print(f"Total unique producs:{len(inventory)}")
            


    elif choice==2:
        if users[username]["role"]!="admin":
            print("Cannot add products")
            continue
        while True:

            raw=input("Enter the name of the product:").strip()
            product=" ".join(raw.split())
            product_lower=product.lower()
            
            if not product:
                print(" product name cannot be empty")
                continue
            if any(items["name"].lower()== product_lower for items in inventory.values()):
                print("Product already exists. Enter a different name.")
                continue
            break
        while True:
            try:
                price=int(input("Enter price: "))
                if price<=0:
                    print("Price must be greater than zero!")
                    continue
                break
            except ValueError:
                print("Please enter a valid integer!")
        while True:
            try:
                stock=int(input("Enter stock: "))
                if stock<0:
                    print("Value cannot be negative:")
                    continue
                break
            except ValueError:
                print("Please enter a valid integer!")
        product_id=f"P{next_id}"

        inventory[product_id]={
            "name": product,
            "price": price,
            "stock": stock
        }
        next_id+=1
        print("="*40)
        print("PRODUCT ADDED SUCCESSFULLY".center(40))
        print("="*40)
        print(f"Product ID:{next_id}")
        print(f"Name      :{product}")
        print(f"Price     : Rs.{price}")
        print(f"Stock     :{stock}")
        print("="*40)
        print(f"Product ID:{product_id}")
           
            
    elif choice==0:
        print("Session Terminated!")
        sys.exit(0)
    else:
        print("Invalid Choice")
        continue

        



import json
import os
import random

DATABASE = "users.json"

# =========================
# LOAD DATABASE
# =========================
def load_users():

    if os.path.exists(DATABASE):

        with open(DATABASE, "r") as file:
            return json.load(file)

    return {}

# =========================
# SAVE DATABASE
# =========================
def save_users(users):

    with open(DATABASE, "w") as file:
        json.dump(users, file, indent=4)

# =========================
# CREATE SUPER ADMIN
# =========================
def create_super_admin():

    users = load_users()

    # Jika owner belum ada
    if "owner" not in users:

        users["owner"] = {
            "email": "owner@gmail.com",
            "password": "owner123",
            "role": "super_admin",
            "coin": 99999,
            "level": 99,
            "exp": 0,
            "hp": 100
        }

        save_users(users)

        print("✅ Super Admin Created!")

# =========================
# REGISTER
# =========================
def register():

    users = load_users()

    print("\n=== REGISTER ===")

    username = input("Username : ")
    email = input("Email    : ")
    password = input("Password : ")

    # CHECK USERNAME
    if username in users:
        print("❌ Username already used!")
        return

    # CHECK EMAIL
    for user in users:

        if users[user]["email"] == email:
            print("❌ Email already used!")
            return

    # CREATE ACCOUNT
    users[username] = {
        "email": email,
        "password": password,
        "role": "player",
        "coin": 0,
        "level": 1,
        "exp": 0,
        "hp": 100
    }

    save_users(users)

    print("✅ Register successful!")

# =========================
# FORGOT PASSWORD
# =========================
def forgot_password():

    users = load_users()

    print("\n=== FORGOT PASSWORD ===")

    username = input("Username : ")
    email = input("Email    : ")

    # CHECK USERNAME
    if username not in users:
        print("❌ Username not found!")
        return

    # CHECK EMAIL
    if users[username]["email"] != email:
        print("❌ Email does not match!")
        return

    # GENERATE OTP
    otp = random.randint(100000, 999999)

    print("\n=== OTP SIMULATION ===")
    print("OTP Code :", otp)

    # INPUT OTP
    user_otp = input("Enter OTP : ")

    if user_otp != str(otp):
        print("❌ Wrong OTP!")
        return

    print("✅ OTP Verified!")

    # NEW PASSWORD
    new_password = input("New Password : ")

    users[username]["password"] = new_password

    save_users(users)

    print("✅ Password changed successfully!")

# =========================
# CHANGE PASSWORD
# =========================
def change_password(username, users):

    print("\n=== CHANGE PASSWORD ===")

    old_password = input("Old Password : ")

    # CHECK OLD PASSWORD
    if old_password != users[username]["password"]:
        print("❌ Wrong old password!")
        return

    new_password = input("New Password : ")

    users[username]["password"] = new_password

    save_users(users)

    print("✅ Password changed successfully!")

# =========================
# PLAYER MENU
# =========================
def player_menu(username, users):

    while True:

        print(f"\n=== PLAYER MENU ({username}) ===")
        print("1. View Profile")
        print("2. Coming Soon")
        print("3. Battle")
        print("4. Change Password")
        print("5. Logout")

        choice = input("Choose : ")

        # =====================
        # VIEW PROFILE
        # =====================
        if choice == "1":

            print("\n=== PROFILE ===")
            print("Username :", username)
            print("Email    :", users[username]["email"])
            print("Role     :", users[username]["role"])
            print("Coin     :", users[username]["coin"])
            print("Level    :", users[username]["level"])
            print("EXP      :", users[username]["exp"])
            print("HP       :", users[username]["hp"])

        # =====================
        # ADD COIN
        # =====================
        elif choice == "2":

            print("Don't Choice Me")

        # =====================
        # BATTLE
        # =====================
        elif choice == "3":

            battle(username, users)

        # =====================
        # CHANGE PASSWORD
        # =====================
        elif choice == "4":

            change_password(username, users)

        # =====================
        # LOGOUT
        # =====================
        elif choice == "5":

            print("✅ Logout successful!")
            break

        else:
            print("❌ Invalid menu!")
# =========================
# ADMIN MENU
# =========================
def admin_menu(username, users):

    while True:

        role = users[username]["role"]

        print(f"\n=== ADMIN MENU ({username}) ===")
        print("1. View All Users")
        print("2. Delete User")

        # SUPER ADMIN ONLY
        if role == "super_admin":

            print("3. Promote Admin")
            print("4. Demote Admin")
            print("5. Logout")

        else:
            print("3. Logout")

        choice = input("Choose : ")

        # =====================
        # VIEW USERS
        # =====================
        if choice == "1":

            print("\n=== USER LIST ===")

            for user, data in users.items():

                print(f"""
Username : {user}
Email    : {data['email']}
Role     : {data['role']}
Coin     : {data['coin']}
Level    : {data['level']}
""")

        # =====================
        # DELETE USER
        # =====================
        elif choice == "2":

            target = input("Username : ")

            # CHECK USER
            if target not in users:
                print("❌ User not found!")
                continue

            # PROTECT SUPER ADMIN
            if users[target]["role"] == "super_admin":
                print("❌ Cannot delete Super Admin!")
                continue

            # PREVENT SELF DELETE
            if target == username:
                print("❌ Cannot delete yourself!")
                continue

            del users[target]

            save_users(users)

            print("✅ User deleted!")

        # =====================
        # PROMOTE ADMIN
        # =====================
        elif choice == "3" and role == "super_admin":

            target = input("Player Username : ")

            # CHECK USER
            if target not in users:
                print("❌ User not found!")
                continue

            # PROTECT SUPER ADMIN
            if users[target]["role"] == "super_admin":
                print("❌ Cannot change Super Admin role!")
                continue

            # CHECK IF ALREADY ADMIN
            if users[target]["role"] == "admin":
                print("❌ User is already admin!")
                continue

            users[target]["role"] = "admin"

            save_users(users)

            print("✅ User promoted to admin!")

        # =====================
        # DEMOTE ADMIN
        # =====================
        elif choice == "4" and role == "super_admin":

            target = input("Admin Username : ")

            # CHECK USER
            if target not in users:
                print("❌ User not found!")
                continue

            # PROTECT SUPER ADMIN
            if users[target]["role"] == "super_admin":
                print("❌ Cannot demote Super Admin!")
                continue

            # CHECK IF TARGET IS ADMIN
            if users[target]["role"] != "admin":
                print("❌ User is not admin!")
                continue

            users[target]["role"] = "player"

            save_users(users)

            print("✅ Admin demoted to player!")

        # =====================
        # LOGOUT
        # =====================
        elif (choice == "5" and role == "super_admin") or \
             (choice == "3" and role != "super_admin"):

            print("✅ Logout successful!")
            break

        else:
            print("❌ Invalid menu!")

# =========================
# LOGIN
# =========================
def login():

    users = load_users()

    print("\n=== LOGIN ===")

    username = input("Username : ")
    password = input("Password : ")

    # CHECK USERNAME
    if username not in users:
        print("❌ Username not found!")
        return

    # CHECK PASSWORD
    if users[username]["password"] != password:
        print("❌ Wrong password!")
        return

    print("✅ Login successful!")

    role = users[username]["role"]

    # ADMIN / SUPER ADMIN
    if role == "admin" or role == "super_admin":
        admin_menu(username, users)

    # PLAYER
    elif role == "player":
        player_menu(username, users)

# =========================
# GAMEPLAY
# =========================

def battle(username, users):

    print("\n=== BATTLE ===")

    exp_gain = random.randint(10, 20)
    coin_gain = random.randint(20, 30)

    users[username]["exp"] += exp_gain
    users[username]["coin"] += coin_gain

    print(f"⚔️ You defeated a monster!")
    print(f"⭐ EXP +{exp_gain}")
    print(f"🪙 Coin +{coin_gain}")

    # LEVEL UP
    if users[username]["level"] <= 5:
        if users[username]["exp"] >= 100:
            users[username]["level"] += 1
            users[username]["exp"] -= 100
            
            print(f"""
====================
🎉 LEVEL UP!
Player : {username}
New Level : {users[username]['level']}
====================
""")
            
    elif users[username]["level"] <= 10:
        if users[username]["exp"] >= 200:
            users[username]["level"] += 1
            users[username]["exp"] -= 200
            
            print(f"""
====================
🎉 LEVEL UP!
Player : {username}
New Level : {users[username]['level']}
====================
""")
    
    save_users(users)

# =========================
# START PROGRAM
# =========================
create_super_admin()

while True:

    print("\n=== GAME LOGIN SYSTEM ===")
    print("1. Register")
    print("2. Login")
    print("3. Forgot Password")
    print("4. Exit")

    menu = input("Choose : ")

    if menu == "1":

        register()

    elif menu == "2":

        login()

    elif menu == "3":

        forgot_password()

    elif menu == "4":

        print("👋 Goodbye!")
        break

    else:
        print("❌ Invalid menu!")
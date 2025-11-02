current_user = {"username": "Alice", "logged_in": True}

def home_page():
    print("Welcome to the homepage! Everyone can see this page.")

def profile_page():
    if current_user["logged_in"]:
        print(f"Welcome to your profile, {current_user['username']}!")
    else:
        print("You must be logged in to view this page.")

def edit_profile():
    if current_user["logged_in"]:
        print("You can edit your profile here.")
    else:
        print("You must be logged in to edit your profile.")

# Simulate
home_page()
profile_page()
edit_profile()

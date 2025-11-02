# Simulate current user status
current_user = {"username": "Alice", "logged_in": True}

# Decorator
def login_required(func):
    def wrapper(*args, **kwargs):
        if not current_user.get("logged_in"):
            print("Error: You must log in first!")
            return None
        return func(*args, **kwargs)
    return wrapper

# Functions that require login
@login_required
def view_profile():
    print(f"Profile page: {current_user['username']}")

@login_required
def edit_profile():
    print(f"Editing profile for {current_user['username']}")

# Function that does NOT require login
def homepage():
    print("Homepage is public!")

# Test
homepage()
view_profile()
edit_profile()

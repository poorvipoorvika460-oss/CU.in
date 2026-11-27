from backend.database import get_database


# --------------------------------
# STUDENT REGISTRATION
# --------------------------------

def register_user(email, password):

    try:
        db = get_database()

        response = db.auth.sign_up({
            "email": email.strip().lower(),
            "password": password
        })

        if response.user is None:
            return False, "Registration failed."

        return True, {
            "user_id": response.user.id,
            "email": response.user.email,
            "message": "Registration successful. Check your email if confirmation is required."
        }

    except Exception as error:
        return False, str(error)


# --------------------------------
# STUDENT LOGIN
# --------------------------------

def login_user(email, password):

    try:
        db = get_database()

        response = db.auth.sign_in_with_password({
            "email": email.strip().lower(),
            "password": password
        })

        if response.user is None:
            return False, "Login failed."

        return True, {
            "user_id": response.user.id,
            "email": response.user.email,
            "message": "Login successful!"
        }

    except Exception as error:
        return False, str(error)


# --------------------------------
# STUDENT LOGOUT
# --------------------------------

def logout_user():

    try:
        db = get_database()
        db.auth.sign_out()

        return True, "Logged out successfully!"

    except Exception as error:
        return False, str(error)
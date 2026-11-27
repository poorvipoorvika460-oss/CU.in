import streamlit as st
from backend.authentication import register_user, login_user


def login_page():

    st.title("CU.in")
    st.subheader("Student Networking Platform")

    st.write("Connect. Collaborate. Grow.")

    choice = st.radio(
        "Choose an option",
        ["Login", "Sign Up"],
        horizontal=True
    )

    if choice == "Login":

        st.subheader("Student Login")

        with st.form("login_form"):

            email = st.text_input("Email Address")
            password = st.text_input(
                "Password",
                type="password"
            )

            submit = st.form_submit_button(
                "Login",
                use_container_width=True
            )

        if submit:

            if not email or not password:
                st.warning("Please enter email and password.")

            else:
                success, result = login_user(email, password)

                if success:
                    st.session_state["user"] = result
                    st.success("Login successful!")
                    st.rerun()

                else:
                    st.error(str(result))

    else:

        st.subheader("Create Student Account")

        with st.form("signup_form"):

            email = st.text_input("Email Address")

            password = st.text_input(
                "Create Password",
                type="password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password"
            )

            submit = st.form_submit_button(
                "Create Account",
                use_container_width=True
            )

        if submit:

            if not email or not password:
                st.warning("Please fill all fields.")

            elif password != confirm_password:
                st.error("Passwords do not match.")

            elif len(password) < 8:
                st.warning(
                    "Password must contain at least 8 characters."
                )

            else:
                success, result = register_user(
                    email,
                    password
                )

                if success:
                    st.success(
                        "Account created! Check your email "
                        "if email confirmation is enabled."
                    )
                else:
                    st.error(str(result))
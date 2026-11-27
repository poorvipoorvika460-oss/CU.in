import streamlit as st

from frontend.login import login_page
from frontend.profile import profile_page
from frontend.directory import directory_page
from frontend.feeds import feeds_page

from backend.authentication import logout_user


# PAGE CONFIGURATION
st.set_page_config(
    page_title="CU.in - Student Network",
    page_icon="🎓",
    layout="wide"
)


# MAIN APPLICATION
def main():

    # CHECK LOGIN
    if "user" not in st.session_state:
        login_page()
        return

    # HANDLE PAGE REDIRECTION
    if "next_page" in st.session_state:
        st.session_state["navigation"] = (
            st.session_state.pop("next_page")
        )

    # SIDEBAR
    st.sidebar.title("🎓 CU.in Menu")

    st.sidebar.write(
        st.session_state["user"].get("email", "Student")
    )

    # LOGOUT
    if st.sidebar.button("Logout"):

        logout_user()

        st.session_state.pop("user", None)
        st.session_state.pop("navigation", None)
        st.session_state.pop("next_page", None)

        st.rerun()

    # NAVIGATION
    menu = st.sidebar.radio(
        "Navigation",
        [
            "Dashboard",
            "My Profile",
            "Student Directory",
            "Feeds",
            "Guide"
        ],
        key="navigation"
    )

    # USER ID
    user_id = st.session_state["user"]["user_id"]

    # DASHBOARD
    if menu == "Dashboard":

        st.title("Welcome to CU.in 🎓")

        st.subheader("Connect. Collaborate. Grow.")

        st.write(
            "Welcome to your CU.in student network."
        )

        if st.session_state.pop(
            "profile_saved_notice", False
        ):
            st.success("Profile saved successfully! 🎉")

        st.info(
            "Explore student profiles, connect with "
            "fellow students and share updates."
        )

    # MY PROFILE
    elif menu == "My Profile":

        saved = profile_page(user_id)

        if saved:
            st.session_state["profile_saved_notice"] = True
            st.session_state["next_page"] = "Student Directory"
            st.rerun()

    # STUDENT DIRECTORY
    elif menu == "Student Directory":

        st.title("👥 Student Directory")

        directory_page()

    # FEEDS
    elif menu == "Feeds":

        feeds_page(user_id)

    # GUIDE
    elif menu == "Guide":

        st.title("📖 CU.in Guide")

        st.subheader("Welcome to the CU.in Student Network")

        st.write(
            "Connect with fellow students, explore "
            "student profiles and share updates."
        )

        st.markdown("""
        ### Available Features

        1. **Dashboard** - View your home page.
        2. **My Profile** - Save and manage your profile.
        3. **Student Directory** - Explore student profiles.
        4. **Feeds** - Create posts and view student updates.
        5. **Logout** - Securely exit your account.
        """)


# RUN APPLICATION
if __name__ == "__main__":
    main()
import streamlit as st
from backend.authentication import get_database


def profile_page(user_id):

    st.title("👤 My Student Profile")
    st.write("Manage your CU.in student information.")

    db = get_database()

    try:
        result = (
            db.table("profiles")
            .select("*")
            .eq("id", user_id)
            .execute()
        )

        profile = result.data[0] if result.data else {}

    except Exception as e:
        st.error(f"Unable to load profile: {e}")
        return False

    with st.form("profile_form"):

        name = st.text_input(
            "Full Name",
            value=profile.get("name", "")
        )

        username = st.text_input(
            "Username",
            value=profile.get("username", "")
        )

        programme = st.text_input(
            "Programme",
            value=profile.get("programme", "")
        )

        submitted = st.form_submit_button(
            "Save Profile"
        )

        if submitted:

            if not name.strip() or not username.strip():
                st.error("Please enter your name and username.")
                return False

            profile_data = {
                "id": user_id,
                "name": name.strip(),
                "username": username.strip(),
                "programme": programme.strip()
            }

            try:
                db.table("profiles").upsert(
                    profile_data,
                    on_conflict="id"
                ).execute()

                st.session_state["profile_saved_notice"] = True
                return True

            except Exception as e:
                st.error(f"Profile could not be saved: {e}")
                return False

    return False
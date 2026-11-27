import streamlit as st
from backend.authentication import get_database


def directory_page():

    st.title("🎓 Student Directory")
    st.write("Connect with fellow CU.in students.")

    db = get_database()

    try:
        result = (
            db.table("profiles")
            .select("id, name, username, programme")
            .execute()
        )

        students = result.data or []

    except Exception as e:
        st.error(f"Database error: {e}")
        return

    if not students:
        st.info("No student profiles available yet.")
        return

    search = st.text_input("Search students")

    for student in students:

        name = student.get("name") or "Student"
        username = student.get("username") or "Not provided"
        programme = student.get("programme") or "Not provided"

        if search.lower() in (
            name + " " + username + " " + programme
        ).lower():

            with st.container(border=True):

                st.subheader("👤 " + name)
                st.write("Username: @" + username)
                st.write("Programme: " + programme)
import streamlit as st


def guide_page():

    st.title("🎓 CU.in Student Guide")

    st.write(
        "Welcome to CU.in! "
        "Your student platform to connect with fellow students."
    )

    st.subheader("How to use CU.in")

    with st.expander("My Profile"):
        st.write("Update your student information.")

    with st.expander("Student Directory"):
        st.write("Search and discover fellow students.")

    with st.expander("Create Post"):
        st.write("Share your thoughts and college updates.")

    with st.expander("Posts"):
        st.write("Read posts shared by students.")

    st.success("Enjoy connecting with fellow students!")
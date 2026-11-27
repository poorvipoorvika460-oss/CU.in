import streamlit as st


def posts_page():

    st.title("📝 Student Posts")

    st.write("Share updates with your fellow CU.in students.")

    with st.form("create_post_form"):

        post_text = st.text_area(
            "What's on your mind?"
        )

        submitted = st.form_submit_button(
            "Publish Post"
        )

        if submitted:

            if post_text.strip():

                if "posts" not in st.session_state:
                    st.session_state["posts"] = []

                st.session_state["posts"].insert(
                    0,
                    {
                        "author": st.session_state["user"].get(
                            "email", "Student"
                        ),
                        "content": post_text.strip()
                    }
                )

                st.success("Post published successfully!")

            else:
                st.warning("Please write something first.")

    st.divider()

    st.subheader("Recent Posts")

    posts = st.session_state.get("posts", [])

    if not posts:

        st.info("No posts yet. Be the first to share!")

    else:

        for post in posts:

            with st.container(border=True):

                st.write("👤 " + post["author"])

                st.write(post["content"])
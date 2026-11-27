import streamlit as st
from backend.authentication import get_database


def create_post_page(user_id):

    st.title("📝 Create a Post")
    st.write("Share something with your fellow students!")

    db = get_database()

    with st.form("create_post_form"):

        title = st.text_input("Post Title")

        content = st.text_area(
            "What's on your mind?",
            height=150
        )

        submitted = st.form_submit_button(
            "Publish Post"
        )

        if submitted:

            if not title.strip() or not content.strip():
                st.warning("Please enter a title and post content.")

            else:
                post_data = {
                    "user_id": user_id,
                    "title": title.strip(),
                    "content": content.strip()
                }

                try:
                    db.table("posts").insert(post_data).execute()

                    st.success("Your post has been published!")
                    st.rerun()

                except Exception as e:
                    st.error(f"Unable to publish post: {e}")


def posts_page():

    st.title("📰 Student Posts")
    st.write("See what fellow students are sharing.")

    db = get_database()

    try:
        result = (
            db.table("posts")
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )

        posts = result.data or []

        if not posts:
            st.info("No posts yet. Be the first to share!")

        for post in posts:

            with st.container(border=True):

                st.subheader(post.get("title", "Untitled Post"))

                st.write(post.get("content", ""))

                st.caption(
                    f"Posted by: {post.get('user_id', 'Student')}"
                )

    except Exception as e:
        st.error(f"Unable to load posts: {e}")
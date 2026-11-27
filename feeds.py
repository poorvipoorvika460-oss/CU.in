import streamlit as st
from backend.database import get_database


def feeds_page(user_id):

    st.title("📰 Student Feeds")
    st.write("Share updates and connect with fellow students.")

    db = get_database()

    current_user_id = str(user_id).strip()

    if not current_user_id:
        st.error("Unable to identify the logged-in student.")
        return

    # CREATE POST
    st.subheader("✍️ Create a Post")

    with st.form("create_post_form"):

        post_content = st.text_area(
            "What's on your mind?",
            placeholder="Share something with your fellow students..."
        )

        submitted = st.form_submit_button("Publish Post")

        if submitted:

            if post_content.strip():

                try:
                    response = db.table("posts").insert({
                        "user_id": current_user_id,
                        "content": post_content.strip()
                    }).execute()

                    if response.data:
                        st.success("Post published successfully!")
                        st.rerun()
                    else:
                        st.error("Post could not be published.")

                except Exception as e:
                    st.error(f"Unable to publish post: {e}")

            else:
                st.warning("Please write something before publishing.")

    st.divider()

    # DISPLAY POSTS
    st.subheader("🌍 Recent Student Posts")

    try:

        # FETCH POSTS
        posts_response = (
            db.table("posts")
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )

        posts = posts_response.data or []

        # FETCH PROFILES
        profiles_response = (
            db.table("profiles")
            .select("*")
            .execute()
        )

        profiles = profiles_response.data or []

        # PROFILE LOOKUP
        profile_map = {}

        for profile in profiles:

            profile_id = str(
                profile.get("id") or ""
            ).strip().lower()

            linked_user_id = str(
                profile.get("user_id") or ""
            ).strip().lower()

            if profile_id:
                profile_map[profile_id] = profile

            if linked_user_id:
                profile_map[linked_user_id] = profile

        if not posts:
            st.info("No posts yet. Be the first to publish!")

        # DISPLAY POSTS
        for post in posts:

            post_user_id = str(
                post.get("user_id") or ""
            ).strip()

            post_id = post.get("id")

            # FIND PROFILE
            profile = profile_map.get(
                post_user_id.lower(), {}
            )

            student_name = (
                profile.get("name")
                or profile.get("full_name")
                or profile.get("username")
                or "Student"
            )

            username = profile.get("username")

            # ONLY THE POST OWNER CAN EDIT OR DELETE
            is_own_post = (
                post_user_id.lower() == current_user_id.lower()
            )

            with st.container(border=True):

                st.subheader(f"👤 {student_name}")

                if username:
                    st.caption(f"@{username}")

                st.write(
                    f"**Programme:** "
                    f"{profile.get('programme') or 'Not provided'}"
                )

                st.write(
                    f"**Academic Year:** "
                    f"{profile.get('academic_year') or 'Not provided'}"
                )

                st.divider()

                st.write(post.get("content", ""))

                st.caption(
                    f"Posted on: {post.get('created_at', '')}"
                )

                # VIEW STUDENT PROFILE
                with st.expander("👤 View Student Profile"):

                    st.write("**Name:**", student_name)

                    st.write(
                        "**Username:**",
                        username or "Not provided"
                    )

                    st.write(
                        "**Programme:**",
                        profile.get("programme") or "Not provided"
                    )

                    st.write(
                        "**Academic Year:**",
                        profile.get("academic_year") or "Not provided"
                    )

                    st.write(
                        "**About:**",
                        profile.get("bio") or "No bio available."
                    )

                    st.write(
                        "**Skills:**",
                        profile.get("skills") or "Not provided."
                    )

                if not profile:
                    st.warning("Student profile not found.")

                # EDIT AND DELETE OWN POSTS
                if is_own_post:

                    st.divider()

                    st.markdown("### ⚙️ Manage Your Post")

                    # EDIT POST
                    with st.expander("✏️ Edit Post"):

                        edited_content = st.text_area(
                            "Update your post",
                            value=post.get("content", ""),
                            key=f"edit_{post_id}"
                        )

                        if st.button(
                            "💾 Save Changes",
                            key=f"save_{post_id}"
                        ):

                            if not edited_content.strip():
                                st.warning("Post cannot be empty.")

                            else:

                                try:

                                    update_response = (
                                        db.table("posts")
                                        .update({
                                            "content": edited_content.strip()
                                        })
                                        .eq("id", post_id)
                                        .eq("user_id", current_user_id)
                                        .execute()
                                    )

                                    if update_response.data:
                                        st.success(
                                            "Post updated successfully!"
                                        )
                                        st.rerun()
                                    else:
                                        st.error(
                                            "No post was updated. "
                                            "Check your database permissions "
                                            "and user ID."
                                        )

                                except Exception as e:
                                    st.error(
                                        f"Unable to edit post: {e}"
                                    )

                    # DELETE POST
                    with st.expander("🗑️ Delete Post"):

                        confirm_delete = st.checkbox(
                            "I confirm that I want to delete this post.",
                            key=f"confirm_{post_id}"
                        )

                        if st.button(
                            "🗑️ Delete Post",
                            key=f"delete_{post_id}",
                            type="primary"
                        ):

                            if not confirm_delete:

                                st.warning(
                                    "Please confirm before deleting."
                                )

                            else:

                                try:

                                    delete_response = (
                                        db.table("posts")
                                        .delete()
                                        .eq("id", post_id)
                                        .eq("user_id", current_user_id)
                                        .execute()
                                    )

                                    if delete_response.data:
                                        st.success(
                                            "Post deleted successfully!"
                                        )
                                        st.rerun()
                                    else:
                                        st.error(
                                            "Post was not deleted. "
                                            "Check database permissions "
                                            "and user ID."
                                        )

                                except Exception as e:
                                    st.error(
                                        f"Unable to delete post: {e}"
                                    )

    except Exception as e:

        st.error(f"Unable to load student posts: {e}")
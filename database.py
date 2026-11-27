import os
from pathlib import Path
from supabase import create_client, Client
from dotenv import load_dotenv

# --------------------------------
# LOAD ENVIRONMENT VARIABLES
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")


# --------------------------------
# DATABASE CONFIGURATION
# --------------------------------

supabase: Client | None = None


def initialize_database():

    global supabase

    if not SUPABASE_URL:
        raise ValueError("SUPABASE_URL is missing in .env file")

    if not SUPABASE_KEY:
        raise ValueError("SUPABASE_KEY is missing in .env file")

    url = SUPABASE_URL.strip().rstrip("/")

    if not url.startswith("https://"):
        raise ValueError("Invalid Supabase URL. Use HTTPS.")

    if "/rest/v1" in url:
        raise ValueError(
            "Use the Project URL, not the REST API URL."
        )

    supabase = create_client(url, SUPABASE_KEY)

    return supabase


# --------------------------------
# GET DATABASE CLIENT
# --------------------------------

def get_database():

    global supabase

    if supabase is None:
        initialize_database()

    return supabase


# --------------------------------
# TEST DATABASE CONNECTION
# --------------------------------

def test_connection():

    try:
        db = get_database()

        result = (
            db.table("profiles")
            .select("id")
            .limit(1)
            .execute()
        )

        return True, "CU.in database connected successfully!"

    except Exception as error:

        return False, str(error)


# --------------------------------
# INSERT STUDENT PROFILE
# --------------------------------

def create_profile(profile_data):

    try:
        db = get_database()

        result = (
            db.table("profiles")
            .insert(profile_data)
            .execute()
        )

        return True, result.data

    except Exception as error:

        return False, str(error)


# --------------------------------
# GET STUDENT PROFILE
# --------------------------------

def get_profile(user_id):

    try:
        db = get_database()

        result = (
            db.table("profiles")
            .select("*")
            .eq("id", user_id)
            .execute()
        )

        return True, result.data

    except Exception as error:

        return False, str(error)


# --------------------------------
# UPDATE STUDENT PROFILE
# --------------------------------

def update_profile(user_id, updated_data):

    try:
        db = get_database()

        result = (
            db.table("profiles")
            .update(updated_data)
            .eq("id", user_id)
            .execute()
        )

        return True, result.data

    except Exception as error:

        return False, str(error)


# --------------------------------
# DELETE STUDENT PROFILE
# --------------------------------

def delete_profile(user_id):

    try:
        db = get_database()

        result = (
            db.table("profiles")
            .delete()
            .eq("id", user_id)
            .execute()
        )

        return True, "Profile deleted successfully!"

    except Exception as error:

        return False, str(error)
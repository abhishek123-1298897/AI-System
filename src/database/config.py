
import os
import streamlit as st
from supabase import create_client, Client


def get_secret(key):
    # First check Render environment variables
    value = os.getenv(key)

    if value:
        return value

    # Otherwise check local Streamlit secrets
    try:
        return st.secrets[key]
    except Exception:
        raise RuntimeError(f"Missing configuration: {key}")


SUPABASE_URL = get_secret("SUPABASE_URL")
SUPABASE_KEY = get_secret("SUPABASE_KEY")

supabase: Client = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)

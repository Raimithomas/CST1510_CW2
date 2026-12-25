
import streamlit as st


def init_session():
    """Make sure the three login values exist, restoring from query params if present."""
    if "logged_in" not in st.session_state:
        saved_user = st.query_params.get("username", "")
        saved_role = st.query_params.get("role", "")

        if saved_user:
            st.session_state["logged_in"] = True
            st.session_state["username"] = saved_user
            st.session_state["role"] = saved_role
        else:
            st.session_state["logged_in"] = False
            st.session_state["username"] = ""
            st.session_state["role"] = ""


def log_in(username, role):
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role

    st.query_params["username"] = username
    st.query_params["role"] = role


def log_out():
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.session_state["role"] = ""

    st.query_params.pop("username", None)
    st.query_params.pop("role", None)


def require_login():
    """Prevent users from accessing pages without logging in."""
    init_session()

    if not st.session_state.get("logged_in", False):
        st.warning("Please log in to access this page.")
        st.stop()

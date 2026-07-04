import streamlit as st
from streamlit_local_storage import LocalStorage

localS = LocalStorage()

st.title("Dashboard")

token = localS.getItem(
    "token"
)

if token:

    st.success(
        "Logged In"
    )

    st.subheader(
        "JWT Token"
    )

    st.code(token)

else:
    st.error(
        "Please Login First"
    )
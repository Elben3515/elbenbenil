import streamlit as st
import requests
from streamlit_local_storage import LocalStorage

localS = LocalStorage()

st.title("Login")

email = st.text_input(
    "Email"
)

password = st.text_input(
    "Password",
    type="password"
)

if st.button("Login"):

    data = {
        "email": email,
        "password": password
    }

    response = requests.post(
        "http://127.0.0.1:8000/login",
        json=data
    )

    result = response.json()

    if response.status_code == 200:

        token = result["access_token"]

        localS.setItem(
            "token",
            token
        )

        st.success(
            "Login Successful"
        )

        st.code(token)

    else:
        st.error(
            result["detail"]
        )
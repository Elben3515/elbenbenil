import streamlit as st
import requests

st.title("Register")

username = st.text_input("Username")
email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Register"):

    data = {
        "username": username,
        "email": email,
        "password": password
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/register",
            json=data,
            timeout=10
        )

        # Check if the response is JSON
        if response.headers.get("Content-Type", "").startswith("application/json"):
            result = response.json()
        else:
            st.error("Backend did not return JSON.")
            st.code(response.text)
            st.stop()

        if response.status_code == 200:
            st.success(result.get("message", "Registration successful"))
        else:
            st.error(result.get("detail", "Registration failed"))

    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to FastAPI server.\n\nStart it using:\n\nuvicorn main:app --reload")

    except requests.exceptions.Timeout:
        st.error("Request timed out.")

    except requests.exceptions.JSONDecodeError:
        st.error("Backend returned invalid JSON.")
        st.write(response.text)

    except Exception as e:
        st.error(f"Unexpected Error: {e}")
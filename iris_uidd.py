
import requests
import streamlit as st

# FastAPI and Streamlit are running inside the same container.
API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(page_title="Iris Flower Predictor", page_icon="🌸")

st.title("🌸 Iris Flower Predictor")

st.write(
    "Enter the flower's four measurements in centimetres. "
    "The prediction comes from the FastAPI backend."
)

with st.form("iris_form"):

    col1, col2 = st.columns(2)

    with col1:
        sepal_length = st.number_input(
            "Sepal length (cm)",
            min_value=0.1,
            max_value=10.0,
            value=5.1,
            step=0.1
        )

        sepal_width = st.number_input(
            "Sepal width (cm)",
            min_value=0.1,
            max_value=10.0,
            value=3.5,
            step=0.1
        )

    with col2:
        petal_length = st.number_input(
            "Petal length (cm)",
            min_value=0.1,
            max_value=10.0,
            value=1.4,
            step=0.1
        )

        petal_width = st.number_input(
            "Petal width (cm)",
            min_value=0.1,
            max_value=10.0,
            value=0.2,
            step=0.1
        )

    submitted = st.form_submit_button("Predict flower")


if submitted:

    payload = {
        "sepal_length": sepal_length,
        "sepal_width": sepal_width,
        "petal_length": petal_length,
        "petal_width": petal_width,
    }

    try:
        with st.spinner("Calling FastAPI..."):

            response = requests.post(
                API_URL,
                json=payload,
                timeout=10
            )

            response.raise_for_status()
            result = response.json()

        st.success(
            f"Predicted flower: **{result['flower_name'].title()}**"
        )

        st.metric(
            "Predicted class",
            result["class_number"]
        )

    except requests.exceptions.ConnectionError:
        st.error("Could not connect to FastAPI. Check whether the backend is running.")

    except requests.exceptions.Timeout:
        st.error("The API took too long to respond. Please try again.")

    except requests.exceptions.HTTPError as exc:
        st.error(f"API returned an error: {exc.response.text}")

    except requests.exceptions.RequestException as exc:
        st.error(f"Request failed: {exc}")

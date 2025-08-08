# api.py

from fastapi import FastAPI
from pydantic import BaseModel
from model.toxicity_model import predict_toxicity
import streamlit as st
import requests


app = FastAPI()

class Comment(BaseModel):
    text: str

@app.post("/predict/")
def predict(comment: Comment):
    prediction = predict_toxicity(comment.text)
    return {"result": prediction}
st.title("🛡️ YouTube Comment Toxicity Detector")

comment = st.text_area("Enter a YouTube comment:")

if st.button("Check Toxicity"):
    if comment.strip() != "":
        response = requests.post(
            "http://127.0.0.1:8000/predict/",
            json={"text": comment}
        )
        if response.status_code == 200:
            result = response.json()["result"]
            for label in result:
                st.write(f"**{label['label']}**: {round(label['score'] * 100, 2)}%")
        else:
            st.error("Something went wrong. Try again.")
    else:
        st.warning("Please enter a comment.")



import streamlit as st

st.title("✅ Streamlit is working!")
st.write("Hello world! This app is running on Python 3.10.")

from fastapi import FastAPI
import json

app = FastAPI()


def get_data_from_json():
    with open('patients_data.json', 'r') as f:
        data = json.load(f)
        
    return data

@app.get("/")
def print_hello():
    return {"message": "hello from FastAPI"}


@app.get("/about")
def about():
    return {"message": "Welcome to about page"}


@app.post("/post_message")
def message():
    return {}

@app.get("/view")
def view():
    data = get_data_from_json()
    return data

@app.get("/patient/{patient_id}")
def view_patient(patient_id:str):
    data = get_data_from_json()
    if patient_id in data:
        return data[patient_id]
    return "patient not found in list"

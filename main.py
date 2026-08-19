from fastapi import FastAPI
import pandas as pd

app = FastAPI() #Instance

global_dict = {
    'data': [{'id': 1}, {'id': 2}]
}
global_surveys = []

@app.get("/") # Insert URL, localhost:8000
def read_root():
    df = pd.read.csv("./students_performance.csv", delimiter=',')
    #Convert dataframe to JSON
    data_json = df.head(5).to_dict(orient="records")
    '''
    Test URL
    '''
    #Return a JSON
    return {"Hello" : "World", "data" : data_json}


@app.get("/surveys") # URL : localhost:800/surveys
def read_surveys():
    return global_dict

@app.post("/surveys")
def post_surveys(user_data: dict):
    #Data from user {"name": "who"}

    print(f'User Name: {user_data['name']}')
    #get data from backend
    print(f'User Data : {user_data}')
    global_surveys.append(user_data['name'])
    return {"MSG" : "See Console - POST /surveys", "data": global_surveys}

@app.get("/surveys/{survey_id}") # URL : localhost:8000/surveys/{id}
def read_surveyid(survey_id:int):
    print(f'Survey ID = {survey_id} ')
    print(type(survey_id))
    return {"MSG" : "See Console"}

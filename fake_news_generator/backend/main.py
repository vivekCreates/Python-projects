from fastapi import FastAPI
from constants import subjects,objects,actions
import random
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost:3000",   # React
    "http://127.0.0.1:5500",
    # add deployed frontend later
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def healthCheck():
    return {'message':"Server health is good"}

@app.get("/news")
def generate_news():
    random_subject = int(random.randint(0,len(subjects)-1))
    random_actions = int(random.randint(0,len(actions)-1))
    random_objects = int(random.randint(0,len(objects)-1))

    news  =  f"{subjects[random_subject]} {actions[random_actions]} {objects[random_objects]}"

    return {
        'message':"News fetch successfully",
        'news':news
    }
    
from fastapi import FastAPI
app = FastAPI()
@app.get("/Users")
def get_users():
    return "Hey, how are you?"

@app.get("/profile")
def get_profile():
    return{"name": "Esther",
            "age":25,
            "city": "London"

    }
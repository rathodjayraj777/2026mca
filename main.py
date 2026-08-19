from fastapi import FastAPI

app=FastAPI()

#route-root
@app.get("/")

#functionn on root dir
def home():
    return{"msg":"good morning"}
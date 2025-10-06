from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def index():
    return {"message": {"name": "YUvraj"}}

@app.get('/about')
def about():
    return "about page"
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()


@app.get('/msg')
def get_msg():
    return {"msg": "hello from roniths server"}

@app.get('/')
def root_msg():
    return {"msg":"yall in home page gooners"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
from fastapi import FastAPI

from mel.routers import users
from mel.schemas import Message

app = FastAPI()


@app.get('/', status_code=200, response_model=Message)
def read_root():
    return {'message': 'Hello World!'}


app.include_router(users.router)

from fastapi import FastAPI

from mel.schemas import Message
from mel.routers import users

app = FastAPI()


@app.get('/', status_code=200, response_model=Message)
def read_root():
    return {'message': 'Olá mundo!'}

app.include_router(users.router)
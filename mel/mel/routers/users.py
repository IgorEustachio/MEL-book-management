from http import HTTPStatus

from fastapi import APIRouter

from mel.schemas import UserOut

router = APIRouter(prefix='/users', tags=['users'])


@router.post('/', status_code=HTTPStatus.CREATED, response_model=UserOut)
def create_user(): ...

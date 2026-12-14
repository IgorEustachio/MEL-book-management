from http import HTTPStatus

from FastAPI import APIRouter

from mel.schemas import UserIn, UserOut

router = APIRouter(prefix='/users', tags=['users'])

@router.post('/', status_code=HTTPStatus.CREATED, response_model=UserOut)
def create_user():
    ...
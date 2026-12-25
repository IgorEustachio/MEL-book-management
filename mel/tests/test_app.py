from dataclasses import asdict
from http import HTTPStatus

import pytest
from sqlalchemy import select

from mel.models import User


def test_read_root(client):
    response = client.get('/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Hello World!'}


@pytest.mark.asyncio
async def test_create_user_db(session):
    session.add(
        User(username='fausto', email='fausto@fausto.com', password='segredo')
    )
    await session.commit()

    user = await session.scalar(select(User).where(User.username == 'fausto'))

    assert asdict(user) == {
        'id': 1,
        'username': 'fausto',
        'email': 'fausto@fausto.com',
        'password': 'segredo',
    }

from uuid import UUID

from app.exceptions import UserAlreadyExistError, UserNotFoundError
from app.models import User


class UsersInMemoryStore:
    def __init__(self):
        self.__users: dict[UUID, User] = {}

    def get(self, user_id: UUID) -> User:
        if user_id not in self.__users:
            raise UserNotFoundError(f"User with id {user_id} not found")
        return self.__users[user_id]

    def list(self) -> list[User]:
        return list(self.__users.values())

    def create(self, user: User) -> UUID:
        if user.id in self.__users:
            raise UserAlreadyExistError(f"User with id {user.id} already exists")

        self.__users[user.id] = user
        return user.id

    def update(self, user_id: UUID, user: User):
        if user_id not in self.__users:
            raise UserNotFoundError(f"User with id {user_id} not found")

        self.__users[user_id] = user

    def delete(self, user_id: UUID):
        if user_id not in self.__users:
            raise UserNotFoundError(f"User with id {user_id} not found")
        del self.__users[user_id]


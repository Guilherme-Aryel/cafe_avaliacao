from abc import ABC, abstractmethod
from collections.abc import Callable
from enum import Enum
from pathlib import Path
from typing import Any

from models.dataclasses.user import User
from models.events_handler import EventsHandler
from services.json_handler import JSONHandler


class GenericPermissions(str, Enum):
    ALL = "ALL"
    OPTIONAL = "OPTIONAL"


class SimpleInterface(ABC):
    @abstractmethod
    def run(self) -> None:
        raise NotImplementedError("Subclasses must implement the run method.")


class Interface(SimpleInterface):
    def __init__(self, accepted_permissions: list[str]) -> None:
        self.accepted_permissions: list[str] = accepted_permissions
        self.dispatch_dict: dict[str, Callable[[], Any]] = {}
        self._event_handler: EventsHandler = EventsHandler(
            JSONHandler(Path(__file__).parent.parent / "data/events.json")
        )

    def validate_user_permission(self, user: User | None) -> bool:
        if user is None:
            if GenericPermissions.OPTIONAL in self.accepted_permissions:
                print(f"Access granted to {self.__class__.__name__}.")
                return True
            print(f"Access denied to {self.__class__.__name__}.")
            return False

        if (
            user
            and user.role in self.accepted_permissions
            or GenericPermissions.ALL in self.accepted_permissions
        ):
            print(f"Access granted to {self.__class__.__name__}.")
            return True

        print(f"Access denied to {self.__class__.__name__}.")
        return False

    def show_available_commands(self) -> None:
        print("Available commands:")
        for command in self.dispatch_dict:
            print(f"- {command}")

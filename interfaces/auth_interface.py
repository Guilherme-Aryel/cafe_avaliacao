from collections.abc import Callable
from getpass import getpass
from time import sleep
from typing import Any, cast

from errors.email import InvalidEmailError
from interfaces.base import GenericPermissions, Interface
from interfaces.confirmation import YNConfirmationInterface
from models.dataclasses.email import Email
from models.dataclasses.user import User, UserHandler
from models.events_handler import EventsHandler
from models.managers.users_manager import UserManager
from utils import clear_terminal


class CancelRequest: ...


class AuthInterface(Interface):
    def __init__(
        self,
        users_manager: UserManager,
        user_handler: UserHandler,
        events_handler: EventsHandler,
    ) -> None:

        super().__init__(accepted_permissions=[GenericPermissions.OPTIONAL])

        self.confirmation: YNConfirmationInterface = YNConfirmationInterface("s")

        self.user_handler: UserHandler = user_handler
        self.users_manager = users_manager
        self.events_handler: EventsHandler = events_handler
        self.dispatch_dict: dict[str, Callable[[], Any]] = {
            "cadastrar": self.register_user,
            "login": self.sign_in_user,
            "logout": self.sign_out_user,
            "sair": lambda: None,
        }

    def register_user(self) -> User | None:
        print("Registering user...")

        username_results: str | CancelRequest = self.get_username()

        if isinstance(username_results, CancelRequest):
            return

        email_results: Email | CancelRequest = self.get_email()

        if isinstance(email_results, CancelRequest):
            return

        password_results: str | CancelRequest = self.get_password()

        if isinstance(password_results, CancelRequest):
            return

        user = User(
            username=username_results, email=email_results, password=password_results
        )

        self.users_manager.register_user(user)
        print(f"Bem-vindo, {user.username}!")

        return user

    def get_email(self, cancel_term: str = "/CANCEL") -> Email | CancelRequest:
        while True:
            address: str = input("Digite o seu email: ")

            if address == cancel_term:
                return CancelRequest()

            try:
                return Email(address)
            except InvalidEmailError:
                print("Email inválido!\n")

    def get_username(self, cancel_term: str = "/CANCEL") -> str | CancelRequest:
        while True:
            username: str = input("Digite um nome de usuário: ")

            if username == cancel_term:
                return CancelRequest()

            if not username:
                print("Não deixe esse campo vazio\n")
                continue

            return username

    def get_password(self, cancel_term: str = "/CANCEL") -> str | CancelRequest:
        while True:
            password: str = getpass(prompt="Digite uma senha: ", echo_char="*")

            if password == cancel_term:
                return CancelRequest()

            if not password:
                print("Não deixe esse campo vazio\n")
                continue

            return password

    def sign_in_user(
        self, required: bool = False, register_if_not_exists: bool = False
    ) -> None:
        print("Logando usuário...")

        first_time: bool = True

        while True:
            if first_time:
                first_time = False
            else:
                clear_terminal()

            username_results: str | CancelRequest = self.get_username()

            if isinstance(username_results, CancelRequest):
                return

            username: str = username_results

            email_results: Email | CancelRequest = self.get_email()

            if isinstance(email_results, CancelRequest):
                return

            email: Email = email_results

            password_results: str | CancelRequest = self.get_password()

            if isinstance(password_results, CancelRequest):
                return

            password: str = password_results

            user: User | None = self.users_manager.get_user(username)

            if user is None:
                if register_if_not_exists:
                    confirmation: bool = self.confirmation.run(
                        "Não existe um usuário cadastrado com esses dados, deseja se cadastrar?[s/n]: "
                    )

                    if not confirmation:
                        print()
                        continue

                    user = User(username, email, password)

                    self.users_manager.register_user(user)
                    self.user_handler.update_user(user)
                    return

                print("Usuário não encontrado!")
                sleep(2)
                continue

            confirmation: bool = self.confirmation.run(
                "Confirma os dados inseridos?[s/n]:"
            )

            if not confirmation:
                continue

            if self.users_manager.authenticate(username, password):
                actor: User | None = self.user_handler.user

                if user.role == "admin":
                    self.events_handler.new_event(
                        user.id,
                        "admin_sign_in",
                        "Alguém logou na sua conta de administrador."
                        if actor is None
                        else f"'{actor.username}' logou na sua conta de administrador.",
                        alert_admins=True,
                    )

                self.events_handler.new_event(
                    user.id,
                    "success_to_sign_in",
                    "Alguém conseguim logar na sua conta."
                    if actor is None
                    else f"'{actor.username}' conseguiu logar na sua conta.",
                )

                print("Usuário autenticado com sucesso!")
                self.user_handler.update_user(user)
                return

            current_user: User = cast(User, self.user_handler.user)

            self.events_handler.new_event(
                current_user.id,
                "attempt_to_sign_in",
                f"'{current_user.username}' tentou logar na sua conta.",
            )

            confirmation = self.confirmation.run(
                "Algo deu errado, deseja tentar novamente?[s/n]: "
            )

            if confirmation:
                continue

            if not required:
                return

            print("Esse login é obrigatório, aperte 's' para tentar novamente!\n")

    def sign_out_user(self) -> None:
        confirmation: bool = self.confirmation.run("Deseja sair da sua conta?[s/n]: ")

        if not confirmation:
            return

        self.user_handler.logout()
        print("Usuário deslogado com sucesso!")

    def run(self) -> None:
        print("- " * 20 + "Autenticação" + " -" * 20)

        last_warning: str | None = None

        while True:
            print("Comandos disponíveis:")

            for command in self.dispatch_dict:
                print(f"- {command}")

            print("- " * 20)

            if last_warning is not None:
                print(last_warning)
                print("- " * 20)

            entry: str = input(">>> ")

            if entry == "sair":
                return

            if entry in self.dispatch_dict:
                self.dispatch_dict[entry]()
                sleep(1)
                last_warning = None
            else:
                last_warning = "< ! > Opção inválida! Tente novamente."

            clear_terminal()

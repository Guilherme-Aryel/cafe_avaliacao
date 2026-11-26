from typing import cast

from interfaces.base import SimpleInterface
from interfaces.confirmation import YNConfirmationInterface
from models.managers.products_manager import (
    ProductManager,
    Product
)
from interfaces.products.sub.product_getters import ProductGetters
from models.money.brl_money import BRLMoney
from interfaces.products.sub.product_events_handler import ProductEventHandler
from interfaces.products.events.base import ProductRegistrationEvent
from models.dataclasses.user import User, UserHandler


class RegisterProductInterface(SimpleInterface):
    
    def __init__(
        self,
        products_manager: ProductManager,
        product_getters: ProductGetters,
        product_event_handler: ProductEventHandler,
        user_handler: UserHandler
    ) -> None:
         
        self.product_event_handler: ProductEventHandler = product_event_handler
        self.products_manager: ProductManager = products_manager
        self.confirmation: YNConfirmationInterface = YNConfirmationInterface("s")
        self.product_getters: ProductGetters = product_getters
        self.user_handler: UserHandler = user_handler
    
    
    def run(self) -> None:
        print("Registrando novo produto...")
                
        while True:
            code: str = self.product_getters.get_product_code()
            name: str = self.product_getters.get_product_name()
            price: float = self.product_getters.get_product_price()
            
            if self.confirmation.run(
                "Deseja registrar esse produto?[s/n]: "
            ):
                break
        
        product: Product = Product(
            code,
            name,
            price=BRLMoney.parse_from_float(price)
        )
        
        self.product_event_handler.lauch_new_event(
            ProductRegistrationEvent(
                product=product,
                actor=(
                    cast(User, self.user_handler.user).username
                    if self.user_handler.is_user_set() else ""
                )
            )
        )

        self.products_manager.register_product(product)
        print(f"'{product.name}' foi registrado com sucesso como produto!")
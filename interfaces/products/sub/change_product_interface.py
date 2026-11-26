from typing import cast

from models.managers.products_manager import ProductManager, Product, InexistentProductCodeError
from interfaces.products.sub.product_getters import ProductGetters
from interfaces.products.sub.product_events_handler import ProductEventHandler
from interfaces.base import SimpleInterface
from models.money.brl_money import BRLMoney
from interfaces.products.events.base import ProductModificationEvent, Modifications
from models.dataclasses.user import User, UserHandler

class ChangeProductInterface(SimpleInterface):
    
    def __init__(
        self,
        products_manager: ProductManager,
        product_getters: ProductGetters,
        product_event_handler: ProductEventHandler,
        user_handler: UserHandler
    ) -> None:
        self.product_event_handler: ProductEventHandler = product_event_handler
        self.products_manager: ProductManager = products_manager
        self.product_getters: ProductGetters = product_getters
        self.user_handler: UserHandler = user_handler
    
    
    def run(self) -> None:
        while True:
            product_code: str = input("Digite o código do produto: ")
            
            if product_code == "cancel":
                return
            
            try:
                product: Product = self.products_manager.get_product(product_code).copy()
            except InexistentProductCodeError:
                print("Código de produto inválido!\n")
                continue
            
            actor: str = (
                cast(User, self.user_handler.user).username
                if self.user_handler.is_user_set() else
                ""
            )
            
            while True:
                print("1. Alterar código do produto;")
                print("2. Alterar nome do produto;")
                print("3. Alterar valor do produto;")
                print("4. Sair")
                
                choice: str = input(">>> ")
                
                modification_event: ProductModificationEvent | None = None
                
                match choice:
                    case "1":
                        new_product_code: str = self.product_getters.get_product_code()
                        
                        self.products_manager.update_product(
                            product_code,
                            updated_code=new_product_code
                        )
                        
                        modification_event = ProductModificationEvent(
                            product=product,
                            new_product=self.products_manager.get_product(new_product_code),
                            actor=actor,
                            modification=Modifications.CODE
                        )
                    
                    case "2":
                        self.products_manager.update_product(
                            product_code,
                            updated_name=self.product_getters.get_product_name()
                        )
                        
                        modification_event = ProductModificationEvent(
                            product=product,
                            new_product=self.products_manager.get_product(product_code),
                            actor=actor,
                            modification=Modifications.NAME
                        )
                    
                    case "3":
                        self.products_manager.update_product(
                            product_code,
                            updated_price=BRLMoney.parse_from_float(
                                self.product_getters.get_product_price()
                            )
                        )
                        
                        modification_event = ProductModificationEvent(
                            product=product,
                            new_product=self.products_manager.get_product(product_code),
                            actor=actor,
                            modification=Modifications.PRICE
                        )
                    
                    case "4": break
                    
                    case _:
                        print("Opção inválida!")
                        continue
                
                if modification_event is not None: # type: ignore
                    self.product_event_handler.lauch_new_event(
                        modification_event
                    )
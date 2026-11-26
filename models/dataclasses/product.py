from dataclasses import dataclass, field
from typing import cast

from models.money.brl_money import BRLMoney


@dataclass
class Product:
    code: str
    name: str
    price: BRLMoney
    is_copy: bool = field(
        kw_only=True,
        default=False
    )

    def __post_init__(self) -> None:
        if not self.code:
            raise ValueError("Product code cannot be empty.")
        
        if not self.name:
            raise ValueError("Product name cannot be empty.")
    
    
    def update_values(
        self,
        code: str | None = None,
        name: str | None = None,
        price: BRLMoney | None = None
    ) -> None:
        if code is not None: self.code = code
        if name is not None: self.name = name
        if price is not None: self.price = price
    

    def to_dict(self) -> dict[str, str | float]:
        """Returns { "code": str, "name": str, "price": float}"""
        return {
            "code": self.code,
            "name": self.name,
            "price": float(self.price)
        }
    
    
    def copy(self) -> "Product":
        return Product(
            self.code,
            self.name,
            self.price,
            is_copy=True
        )


    @classmethod
    def from_dict(cls, data: dict[str, str | float]) -> "Product":
        return cls(
            code=cast(str, data["code"]),
            name=cast(str, data["name"]),
            price=BRLMoney.parse_from_float(cast(float, data["price"]))
        )
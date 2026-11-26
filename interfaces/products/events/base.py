from abc import ABC
from dataclasses import dataclass, field
from typing import Any
from datetime import datetime
from enum import Enum

from models.dataclasses.product import Product


class Modifications(str, Enum):
    CODE = "code"
    NAME = "name"
    PRICE = "price"
    DEFAULT = "undefined"


@dataclass
class ProductEvent(ABC):
    type: str
    product: Product
    message: str = ""
    actor: str = "No one"
    timestamp: str = field(
        init=False,
        default=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
    
    def __post_init__(self) -> None:
        if not self.actor:
            self.actor = "No one"
    
    
    def to_dict(self) -> dict[str, Any]:
        """Returns { "type": str, "payload": { "message": str, "product": { "code": str, "name": str }, "timestamp": str}}"""
        product: dict[str, str | float] = self.product.to_dict()
        
        return {
            "type": self.type,
            "payload": {
                "message": self.message,
                "product": product,
                "timestamp": self.timestamp
            }
        }


@dataclass
class ProductRegistrationEvent(ProductEvent):
    type: str = field(
        init=False,
        default="registration"
    )
    
    def __post_init__(self) -> None:
        if not self.message:
            date, time = self.timestamp.split(" ")
            self.message = f"Product {self.product.code} ('{self.product.name}') was registered at {time} in {date} by {self.actor}"


@dataclass
class ProductUnregistrationEvent(ProductEvent):
    type: str = field(
        init=False,
        default="unregistration"
    )
    
    def __post_init__(self) -> None:
        if not self.message:
            date, time = self.timestamp.split(" ")
            self.message = f"Product {self.product.code} ('{self.product.name}') was unregistered at {time} in {date} by {self.actor}"


@dataclass
class ProductModificationEvent(ProductEvent):
    type: str = field(
        init=False,
        default="modification"
    )
    
    modification: Modifications = Modifications.DEFAULT
    new_product: Product | None = None
    
    def __post_init__(self) -> None:
        if not self.message:
            date, time = self.timestamp.split(" ")
            self.message = f"Product {self.product.code} ('{self.product.name}') {self.modification} was modifed at {time} in {date} by {self.actor}"
    
    
    def to_dict(self) -> dict[str, Any]:
        data = super().to_dict()
        
        data["payload"]["new_product"] = (
            self.new_product.to_dict()
            if self.new_product is not None else None
        )
        
        data["payload"]["modification"] = self.modification
        
        return data
from pathlib import Path

from services.json_handler import JSONHandler
from interfaces.products.events.base import ProductEvent


class ProductEventHandler:
    """Register events in a json file"""
    
    def __init__(self) -> None:
        self.json_handler: JSONHandler = JSONHandler(
            Path("data/products_registry.json")
        )
    
    
    def lauch_new_event(self, event: ProductEvent) -> None:
        "Register a event in a json file"
        
        data = self.json_handler.read_json({})
        code: str = event.product.code
        
        if code not in data:
            data[code] = {}
        
        data[code][event.timestamp] = event.to_dict()
        print("data:", data)
        self.json_handler.write_json(data)
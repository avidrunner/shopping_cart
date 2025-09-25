"""
Sanlam Shopping Cart Improvemnt Exercise
====================================

This file implement a shopping cart system
that preserves the original business functionality while improving code quality.

Key improvements:
-Proper data models using dataclasses
-Decimal calculations for financial calculations
-lear separation of concerns
-Better error handling
-Type hints which helps maintainability
"""

from dataclasses import dataclass
from decimal import Decimal
from typing import Dict, Optional
from collections import defaultdict
import uuid


@dataclass
class CartItem:
    """Represents an item in the shopping cart """
    name: str
    price: Decimal
    quantity: int = 0
    
    def __post_init__(self):
        # Validate item data after initialization
        if self.quantity < 0:
            raise ValueError("Quantity cannot be negative")
        if self.price < 0:
            raise ValueError("Price cannot be negative")
        if not self.name.strip():
            raise ValueError("Item name cannot be empty")
        

    
    @property
    def total_price(self) -> Decimal:
        # Calculate total price for item
        return self.price * self.quantity
    
    def add_quantity(self, quantity: int) -> None:
        # Add quantity to existing item
        if quantity < 0:
            raise ValueError("Cannot add negative quantity")
        self.quantity += quantity


class ShoppingCart:
    """Represents a shopping cart containing items """
    
    def __init__(self, cart_id: str):
        self.cart_id = cart_id
        self._items: Dict[str, CartItem] = {}  # item_key -> CartItem

    
    def _generate_item_key(self, name: str, price: Decimal) -> str:
        """Generate a unique key for an item based on name and price """
        return f"{name}_{price}"
    
    
    def add_item(self, name: str, price: Decimal, quantity: int) -> None:
        """Add item to cart or update quantity if it already exists """
        item_key = self._generate_item_key(name, price)
        
        if item_key in self._items:
            # Item exists, update quantity
            self._items[item_key].add_quantity(quantity)
        else:
            # New item
            self._items[item_key] = CartItem(name=name, price=price, quantity=quantity)


    
    def get_total(self) -> Decimal:
        """Calculate total price of all items in cart"""
        return sum(item.total_price for item in self._items.values())
    
    
    def is_empty(self) -> bool:
        """Check if the cart is empty """
        return len(self._items) == 0
    
    
    def get_items(self) -> Dict[str, CartItem]:
        """Get a copy of all items in the cart"""
        return self._items.copy()
    


class ShoppingCartService:
    """Service class to manage multiple shopping carts """
    
    def __init__(self):
        self._carts: Dict[str, ShoppingCart] = {}
    


    def _get_or_create_cart(self, cart_id: str) -> ShoppingCart:
        # Get existing cart or create a new one
        if cart_id not in self._carts:
            self._carts[cart_id] = ShoppingCart(cart_id)
        return self._carts[cart_id]
    

    def add_item_to_cart(self, cart_id: str, item_name: str, price: float, quantity: int) -> str:
        """
        Add an item to a cart and return the total.
        
        Args:
            cart_id: Unique identifier for the cart
            item_name: Name of the item to add
            price: Price per unit of the item
            quantity: Number of items to add
            
        Returns:
            String message with the new total
            
        Raises:
            ValueError: If any input parameters are invalid
        """
        try:
            # Convert float to Decimal; better for financial calculations
            decimal_price = Decimal(str(price))
            
            # Get or create cart
            cart = self._get_or_create_cart(cart_id)
            
            # Add item to cart
            cart.add_item(item_name, decimal_price, quantity)
            
            # Calculate and return total
            total = cart.get_total()
            
            # print(f"Cart {cart_id} total: {total}")
            return f"Item added. Total: {total}"
            
        except (ValueError, TypeError) as e:
            raise ValueError(f"Invalid input: {e}")
    

    def get_cart_total(self, cart_id: str) -> str:
        """
        Get the total price for a cart.
        
        Args:
            cart_id: Unique ID for the cart
            
        Returns:
            String message with the total or error message
        """
        if cart_id not in self._carts:
            return "Cart not found"
        
        cart = self._carts[cart_id]
        total = cart.get_total()
        return f"Total: {total}"
    
    def get_cart(self, cart_id: str) -> Optional[ShoppingCart]:
        # Get a cart by ID
        # Use Optional to handle None Case
        return self._carts.get(cart_id)


# Flask/FastAPI-style controller equivalent
class ShoppingCartController:
    """
    Controller class that would handle HTTP requests in a web framework.
    This mimics the original Spring Boot controller structure.
    """
    
    def __init__(self):
        self.service = ShoppingCartService()
    
    def add_item(self, cart_id: str, item_name: str, price: float, quantity: int) -> str:
        """Handle POST /shop/addItem"""
        try:
            return self.service.add_item_to_cart(cart_id, item_name, price, quantity)
        except ValueError as e:
            return f"Error: {e}"
    
    def get_total(self, cart_id: str) -> str:
        """Handle GET /shop/getTotal"""
        return self.service.get_cart_total(cart_id)


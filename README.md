# Sanlam Shopping Cart Improvemnt Exercise - Solution Summary


# Approach:
This file contains the approach undertake for this exercise.  Where heading 

# Objective:
 Improvements that enhance the code's readability, maintainability, efficiency, and correctness whilst
preserving the existing business functionality.

# Approach: 
-Convert Java Spring Boot -> Python: use  ChatGPT for this conversion
-Identify and replace weak/poor coding practises with more robust coding standards
-Add validation and error handling


# Key Choices 
1. Data Structure
FROM: String concatenation(`item_price`)
TO: Structured `CartItem` dataclass
REASON: Eliminates parsing errors, improves maintainability

2. Number Accuracy
FROM: `double` (floating-point)
TO: `Decimal` 
REASON: More precise for money calculations

3. Architecture 
FROM: Monolithic controller
TO: `CartItem` -> `ShoppingCart` -> `ShoppingCartService` -> `Controller`
REASON: Single responsibility principle, easier to dev & test

4. Input Validation
FROM: No validation
TO: Perform validation in `__post_init__`
REASON: Prevent invalid states, and helpful error messages

5. Type Safety
FROM: No type hints
TO: Use type hints 
REASON: Better runtime error prevention


# Highlights
key highlights in `shopping_cart.py` are:

```python
@dataclass
class CartItem:
    name: str
    price: Decimal
    quantity: int = 0
    
    def __post_init__(self):
        # validation
        
class ShoppingCart:
    def add_item(self, name: str, price: Decimal, quantity: int):
        # item management
        
class ShoppingCartService:  
    def add_item_to_cart(self, cart_id: str, item_name: str, price: float, quantity: int) -> str:
        # system logic with error handling
```



# Libraries

- `dataclasses`: Auto-generates boilerplate for data structures
- `decimal.Decimal`: Precise financial calculations  
- `typing`: Type hints 
- `collections`: Standard python data structures




# Summary

This solution improves the original shopping cart code while maintaining the orginal business functionality. It uses a modular design to aid maintenance.  It uses types to help dev & test workflows. 

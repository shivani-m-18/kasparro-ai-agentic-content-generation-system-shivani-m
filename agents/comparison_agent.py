def generate_comparison(parsed_product):
    """
    Generate a structured comparison between the given product and a fictional Product B.
    
    Args:
        parsed_product: Dictionary with normalized product keys (name, concentration,
                       skin_type, ingredients, benefits, usage, side_effects, price)
        
    Returns:
        Dictionary containing structured comparison between Product A (given product)
        and Product B (fictional product)
    """
    # Create fictional Product B
    product_b = {
        "name": "RadiantGlow Vitamin C Serum",
        "ingredients": "Vitamin C, Niacinamide",
        "benefits": "Brightening, Reduces fine lines",
        "price": "₹899"
    }
    
    return {
        "product_a": {
            "name": parsed_product.get("name", ""),
            "ingredients": parsed_product.get("ingredients", ""),
            "benefits": parsed_product.get("benefits", ""),
            "price": parsed_product.get("price", "")
        },
        "product_b": product_b,
        "comparison": {
            "name": {
                "product_a": parsed_product.get("name", ""),
                "product_b": product_b["name"]
            },
            "ingredients": {
                "product_a": parsed_product.get("ingredients", ""),
                "product_b": product_b["ingredients"]
            },
            "benefits": {
                "product_a": parsed_product.get("benefits", ""),
                "product_b": product_b["benefits"]
            },
            "price": {
                "product_a": parsed_product.get("price", ""),
                "product_b": product_b["price"]
            }
        }
    }


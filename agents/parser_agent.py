def parse_product(product_data):
    """
    Parse and normalize product data into a clean internal dictionary.
    
    Args:
        product_data: Dictionary containing product information with original keys
        
    Returns:
        Dictionary with normalized keys: name, concentration, skin_type, 
        ingredients, benefits, usage, side_effects, price
    """
    return {
        "name": product_data.get("Product Name", ""),
        "concentration": product_data.get("Concentration", ""),
        "skin_type": product_data.get("Skin Type", ""),
        "ingredients": product_data.get("Key Ingredients", ""),
        "benefits": product_data.get("Benefits", ""),
        "usage": product_data.get("How to Use", ""),
        "side_effects": product_data.get("Side Effects", ""),
        "price": product_data.get("Price", "")
    }


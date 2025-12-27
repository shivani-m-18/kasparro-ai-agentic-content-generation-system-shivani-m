def generate_content_blocks(parsed_product):
    """
    Generate reusable structured content blocks from parsed product data.
    
    Args:
        parsed_product: Dictionary with normalized product keys (name, concentration,
                       skin_type, ingredients, benefits, usage, side_effects, price)
        
    Returns:
        Dictionary containing structured content blocks: product_overview, benefits,
        usage_instructions, safety_information, pricing
    """
    return {
        "product_overview": {
            "name": parsed_product.get("name", ""),
            "concentration": parsed_product.get("concentration", ""),
            "ingredients": parsed_product.get("ingredients", ""),
            "skin_type": parsed_product.get("skin_type", "")
        },
        "benefits": parsed_product.get("benefits", "").split(", "),
        "usage_instructions": {
            "instructions": parsed_product.get("usage", "")
        },
        "safety_information": {
            "side_effects": parsed_product.get("side_effects", "")
        },
        "pricing": {
            "price": parsed_product.get("price", "")
        }
    }


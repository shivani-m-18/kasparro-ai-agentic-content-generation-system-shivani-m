def generate_questions(parsed_product):
    """
    Generate user questions based on parsed product data.
    
    Args:
        parsed_product: Dictionary with normalized product keys (name, concentration,
                       skin_type, ingredients, benefits, usage, side_effects, price)
        
    Returns:
        Dictionary with questions grouped by category: Informational, Usage, Safety,
        Purchase, Comparison
    """
    name = parsed_product.get("name", "")
    concentration = parsed_product.get("concentration", "")
    skin_type = parsed_product.get("skin_type", "")
    ingredients = parsed_product.get("ingredients", "")
    benefits = parsed_product.get("benefits", "")
    usage = parsed_product.get("usage", "")
    side_effects = parsed_product.get("side_effects", "")
    price = parsed_product.get("price", "")
    
    return {
        "Informational": [
            f"What is {name}?",
            f"What is the concentration of Vitamin C in {name}?",
            f"What are the key ingredients in {name}?",
            f"What skin types is {name} suitable for?",
            f"What are the benefits of using {name}?",
            f"How does {name} help with brightening?",
            f"Does {name} help fade dark spots?",
            f"What is the Vitamin C concentration in this product?"
        ],
        "Usage": [
            f"How do I use {name}?",
            f"How many drops of {name} should I apply?",
            f"When should I apply {name}?",
            f"Should I apply {name} before or after sunscreen?",
            f"Can I use {name} at night?",
            f"How often should I use {name}?"
        ],
        "Safety": [
            f"Are there any side effects of using {name}?",
            f"Is {name} safe for sensitive skin?",
            f"What should I do if I experience tingling with {name}?",
            f"Can I use {name} if I have {skin_type} skin?",
            f"Is {name} suitable for sensitive skin?"
        ],
        "Purchase": [
            f"What is the price of {name}?",
            f"How much does {name} cost?",
            f"Where can I buy {name}?",
            f"Is {price} the final price for {name}?"
        ],
        "Comparison": [
            f"How does {name} compare to other Vitamin C serums?",
            f"Is {concentration} a good concentration for Vitamin C?",
            f"How does {name} with {ingredients} compare to products with different ingredients?"
        ]
    }


def build_pages(parsed_product, questions, content_blocks, comparison_data):
    """
    Build three JSON-serializable page dictionaries from provided data.
    
    Args:
        parsed_product: Dictionary with normalized product keys
        questions: Dictionary with questions grouped by category
        content_blocks: Dictionary with structured content blocks
        comparison_data: Dictionary with product comparison data
        
    Returns:
        Dictionary containing three pages: faq_page, product_page, comparison_page
    """
    # Build FAQ page from questions
    faq_page = {
        "title": f"Frequently Asked Questions - {parsed_product.get('name', '')}",
        "questions": questions
    }
    
    # Build product page from parsed_product and content_blocks
    product_page = {
        "title": parsed_product.get("name", ""),
        "overview": content_blocks.get("product_overview", {}),
        "benefits": content_blocks.get("benefits", []),
        "usage_instructions": content_blocks.get("usage_instructions", {}),
        "safety_information": content_blocks.get("safety_information", {}),
        "pricing": content_blocks.get("pricing", {})
    }
    
    # Build comparison page from comparison_data
    comparison_page = {
        "title": "Product Comparison",
        "products": {
            "product_a": comparison_data.get("product_a", {}),
            "product_b": comparison_data.get("product_b", {})
        },
        "comparison": comparison_data.get("comparison", {})
    }
    
    return {
        "faq_page": faq_page,
        "product_page": product_page,
        "comparison_page": comparison_page
    }


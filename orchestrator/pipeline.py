from agents.parser_agent import parse_product
from agents.question_agent import generate_questions
from agents.content_agent import generate_content_blocks
from agents.comparison_agent import generate_comparison
from agents.template_agent import build_pages


def run_pipeline(product_data):
    """
    Orchestrate the complete content generation pipeline.
    
    This function executes the following steps in sequence:
    1. Parse product data into normalized format
    2. Generate user questions from parsed product
    3. Generate content blocks from parsed product
    4. Generate comparison data from parsed product
    5. Build three pages (FAQ, Product, Comparison) from all generated data
    
    Args:
        product_data: Dictionary containing product information with original keys
        
    Returns:
        Dictionary containing three pages: faq_page, product_page, comparison_page
    """
    # Step 1: Parse product data into normalized format
    parsed_product = parse_product(product_data)
    
    # Step 2: Generate user questions from parsed product
    questions = generate_questions(parsed_product)
    
    # Step 3: Generate content blocks from parsed product
    content_blocks = generate_content_blocks(parsed_product)
    
    # Step 4: Generate comparison data from parsed product
    comparison_data = generate_comparison(parsed_product)
    
    # Step 5: Build pages from all generated data
    pages = build_pages(parsed_product, questions, content_blocks, comparison_data)
    
    # Return the final pages dictionary
    return pages


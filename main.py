import json
from orchestrator.pipeline import run_pipeline

PRODUCT_DATA = {
    "Product Name": "GlowBoost Vitamin C Serum",
    "Concentration": "10% Vitamin C",
    "Skin Type": "Oily, Combination",
    "Key Ingredients": "Vitamin C, Hyaluronic Acid",
    "Benefits": "Brightening, Fades dark spots",
    "How to Use": "Apply 2–3 drops in the morning before sunscreen",
    "Side Effects": "Mild tingling for sensitive skin",
    "Price": "₹699"
}


# Run the pipeline
pages = run_pipeline(PRODUCT_DATA)

# Extract individual pages
faq_page = pages["faq_page"]
product_page = pages["product_page"]
comparison_page = pages["comparison_page"]

# Save pages as JSON files in the output folder
with open("output/faq_page.json", "w", encoding="utf-8") as f:
    json.dump(faq_page, f, indent=2, ensure_ascii=False)

with open("output/product_page.json", "w", encoding="utf-8") as f:
    json.dump(product_page, f, indent=2, ensure_ascii=False)

with open("output/comparison_page.json", "w", encoding="utf-8") as f:
    json.dump(comparison_page, f, indent=2, ensure_ascii=False)


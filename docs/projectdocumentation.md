# Multi-Agent Content Generation System

## Problem Statement
The objective of this project is to design and implement a modular agentic automation system that converts structured product data into machine-readable content pages. The system must operate without external data sources and demonstrate clear agent boundaries, orchestration flow, reusable logic blocks, and structured JSON output.

## Solution Overview
This system is built using a multi-agent architecture where each agent is responsible for a single, well-defined task. The agents are orchestrated through a central pipeline that executes them in a deterministic sequence to produce structured content pages such as FAQs, product descriptions, and comparisons.

## Scope & Assumptions
- The system operates only on the provided product dataset.
- No external data, APIs, or research are used.
- Comparison data uses a fictional product with a similar structure.
- Output is strictly machine-readable JSON.
- The system is designed to be extensible to additional products or page types.

## System Design

### Agent Responsibilities
- **Parser Agent**: Normalizes raw product input into a clean internal model.
- **Question Generation Agent**: Generates categorized user questions based on product data.
- **Content Logic Agent**: Creates reusable content blocks such as benefits, usage, safety, and pricing.
- **Comparison Agent**: Generates structured comparison data between the product and a fictional alternative.
- **Template Agent**: Assembles final content pages using templates and generated blocks.

### Orchestration Flow
The system uses a step-based orchestration pipeline:
1. Parse product data
2. Generate user questions
3. Generate reusable content blocks
4. Generate comparison data
5. Assemble structured JSON pages

Each agent communicates through clearly defined inputs and outputs, with no shared global state.

### Output Structure
The final outputs are:
- `faq_page.json`
- `product_page.json`
- `comparison_page.json`

All outputs are deterministic, cleanly structured, and machine-readable.

## Conclusion
This project demonstrates production-style agentic system design, focusing on modularity, clarity, and maintainability. The architecture supports easy extension and reflects real-world applied AI system design practices.

# Automated Invoice Generator (Python)

This is a simple Python-based invoice generator I built to automate the process of creating invoices for small businesses.

The application runs in the terminal, collects customer and product details, stores invoice records in a JSON file, and generates a clean PDF invoice using ReportLab.

I built this project to practice backend Python concepts such as data handling, file operations, and basic automation.


## Features
- Collects customer and invoice details via the command line
- Supports multiple items per invoice
- Automatically calculates subtotals and grand total
- Saves invoice records in a JSON file for future reference
- Generates a branded PDF invoice
- Basic input validation to prevent common errors


## Technologies Used
- Python
- ReportLab (PDF generation)
- JSON (data storage)
- File handling
- Datetime module


## How It Works
1. The user enters customer and invoice details.
2. Products are added one by one with quantity and price.
3. The program calculates totals automatically.
4. Invoice data is saved locally in a JSON file.
5. A PDF invoice is generated and saved using the invoice number.



"""
Helper Script: Generate a 100-Page Sample Product Manual (PDF)
Uses pypdf / reportlab or basic string writing to generate a PDF for testing.
"""

import os

def generate_sample_pdf(filepath: str, total_pages: int = 100):
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas
        
        print(f"Generating synthetic {total_pages}-page PDF manual at '{filepath}'...")
        c = canvas.Canvas(filepath, pagesize=letter)
        
        products = ["Smart Home Hub X1", "Pro Clean Robot Vacuum", "Ultra Soundbar 5000", "EcoTherm Thermostat"]
        sections = ["Safety Precautions", "Installation Guide", "Operation Instructions", "Troubleshooting & Maintenance", "Warranty & Support"]

        for page in range(1, total_pages + 1):
            product = products[(page - 1) % len(products)]
            section = sections[(page - 1) % len(sections)]
            
            c.setFont("Helvetica-Bold", 16)
            c.drawString(50, 750, f"Product Manual: {product}")
            c.setFont("Helvetica-Bold", 12)
            c.drawString(50, 730, f"Section {((page - 1) % 5) + 1}: {section} (Page {page})")
            
            c.setFont("Helvetica", 10)
            text_lines = [
                f"Item Model Number: SHH-{1000 + page}",
                f"Specifications for page {page}: Input Voltage 120V-240V AC, Power Consumption 15W.",
                f"Operational Status Code: ERR-{200 + page} indicates sensor timeout.",
                "To reset the device, press and hold the power button for 10 seconds until the LED flashes blue.",
                "Ensure ventilation ports are unobstructed to prevent overheating during high-performance operation.",
                "For technical assistance or spare parts, contact support@techmanuals.example.com."
            ]
            
            y = 700
            for line in text_lines:
                c.drawString(50, y, line)
                y -= 20
                
            c.drawString(50, 50, f"Page {page} of {total_pages} - Confidential & Proprietary")
            c.showPage()
            
        c.save()
        print(f"Successfully generated '{filepath}' ({total_pages} pages).")
    except ImportError:
        print("reportlab is not installed. Creating a minimal raw PDF fallback...")
        create_raw_minimal_pdf(filepath, total_pages)

def create_raw_minimal_pdf(filepath: str, pages: int):
    """Fallback generator using standard pypdf tools if reportlab is unavailable."""
    from pypdf import PdfWriter, PageObject
    
    # We create a simple valid PDF using pypdf writer
    writer = PdfWriter()
    for i in range(1, pages + 1):
        writer.add_blank_page(width=612, height=792)
    
    with open(filepath, "wb") as f:
        writer.write(f)
    print(f"Created basic {pages}-page PDF outline at '{filepath}'.")

if __name__ == "__main__":
    generate_sample_pdf("sample_product_manual.pdf", 100)

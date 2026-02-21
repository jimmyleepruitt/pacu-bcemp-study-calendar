from weasyprint import HTML

try:
    html_file = 'calendar.html'
    pdf_file = 'calendar1.pdf'
    HTML(filename=html_file).write_pdf(pdf_file)
    print("PDF successfully created as:", pdf_file)
except Exception as e:
    print("Error during PDF creation:", e)

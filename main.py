from fastapi import FastAPI, Form
from fastapi.responses import StreamingResponse, HTMLResponse, FileResponse
from weasyprint import HTML
import io
import os

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def serve_calendar():
    with open("calendar.html", "r") as f:
        return HTMLResponse(content=f.read())

@app.get("/pacu-logo.png")
async def serve_logo():
    if os.path.exists("pacu-logo.png"):
        return FileResponse("pacu-logo.png", media_type="image/png")
    return HTMLResponse(content="", status_code=404)

@app.post("/pdf")
async def html_to_pdf(html: str = Form(...)):
    pdf_file = io.BytesIO()
    HTML(string=html).write_pdf(pdf_file)
    pdf_file.seek(0)
    headers = {"Content-Disposition": "attachment; filename=calendar.pdf"}
    return StreamingResponse(pdf_file, media_type="application/pdf", headers=headers)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)

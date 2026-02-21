# PACU BCEMP Study Calendar

## Overview

This is a web application that serves a study calendar for PACU (Post-Anesthesia Care Unit) BCEMP (Board Certified Emergency Medicine Physician) exam preparation. The app displays an HTML calendar page and provides functionality to convert it to PDF format. It's a simple, focused tool with two main capabilities: serving the calendar as a web page and generating downloadable PDFs from HTML content.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Web Framework
- **FastAPI** is used as the backend web framework, running on **Uvicorn** at port 5000.
- The app serves static HTML directly from a file (`calendar.html`) rather than using a templating engine — keeping things simple since the calendar is a single, self-contained page.

### Routes
- `GET /` — Serves the study calendar HTML page directly from `calendar.html`
- `GET /pacu-logo.png` — Serves the logo image if it exists (static file serving)
- `POST /pdf` — Accepts HTML as form data, converts it to PDF using WeasyPrint, and returns it as a downloadable file

### PDF Generation
- **WeasyPrint** is used for HTML-to-PDF conversion. It handles CSS styling including `@page` directives for print layout (letter size, 1-inch margins).
- There are two ways to generate PDFs:
  1. Via the `/pdf` API endpoint (runtime, on-demand)
  2. Via the standalone script `make_calendar_pdf.py` (offline/batch generation)

### Frontend
- The calendar is a single static HTML file (`calendar.html`) with inline CSS styling.
- Uses the Montserrat font family with Arial as fallback.
- Color scheme: Orange (`#FF6600`) for primary headings, Teal/Blue (`#2E6C8E`) for secondary elements.
- The HTML is designed to be print-friendly with `@page` CSS rules.

### File Structure
- `main.py` — FastAPI application entry point
- `calendar.html` — The study calendar HTML page (self-contained with inline styles)
- `make_calendar_pdf.py` — Standalone script to generate PDF from the calendar HTML
- `pacu-logo.png` — Logo image (not currently present in project)

## External Dependencies

### Python Packages
- **FastAPI** — Web framework for serving the app and API endpoints
- **Uvicorn** — ASGI server to run FastAPI
- **WeasyPrint** — HTML/CSS to PDF converter (requires system-level dependencies like Cairo, Pango, and GDK-PixBuf)
- **python-multipart** — Required by FastAPI for form data parsing (used in the `/pdf` endpoint)

### System Dependencies (Nix)
- **pango** — Text layout library required by WeasyPrint
- **fontconfig** — Font configuration library
- **gdk-pixbuf** — Image loading library
- **gobject-introspection** — GObject introspection library
- **harfbuzz** — Text shaping library
- **freetype** — Font rendering library
- **glib** — Core utility library

### Workflow Configuration
- The "Start application" workflow sets `LD_LIBRARY_PATH` to include Nix store paths for pango, fontconfig, gdk-pixbuf, and gobject-introspection before running `python main.py`.

### No Database
- This application has no database. All content is served from static files.

### No External APIs or Auth
- No external API integrations or authentication mechanisms are used. This is a straightforward content-serving application.

## Recent Changes (Feb 2026)
- Fixed `make_calendar_pdf.py` to use `HTML(filename=...)` instead of positional arg
- Fixed `main.py`: added root route, uvicorn runner, and proper static file serving
- Added missing `uvicorn` and `python-multipart` dependencies
- Fixed calendar.html table column widths (were 114%, now 100%)
- Configured proper LD_LIBRARY_PATH for WeasyPrint system dependencies

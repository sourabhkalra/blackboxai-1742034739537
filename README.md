# Auto-Documenter Workspace (Second Brain)

Welcome to your personalized Auto-Documenter. This tool acts as an intelligent assistant that takes your unstructured thoughts, screenshots, presentations, and code snippets, and transforms them into beautifully structured Obsidian notes and professional GitHub repositories.

## Zero Setup Required

This application requires no API keys, no cloud services, and no complex configuration. It uses a local Vector Database to remember your inputs, and connects to LM Studio (running locally on port 1234) for AI processing.

## How to Run

1. Open your terminal in this directory.
2. Install the necessary system dependencies (like Tesseract OCR for images):
   ```bash
   sudo apt-get update && sudo apt-get install -y tesseract-ocr
   ```
3. Install the Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start LM Studio on your computer and make sure the "Local Inference Server" is running on port 1234.
5. Start the workspace UI:
   ```bash
   streamlit run app/main.py
   ```
6. A web browser will open automatically.

## How to Use

1. **Feed the Brain:** Drop PDFs, images, PPTX files, or type raw thoughts into the "Drop Zone". The system automatically extracts text and saves it to your local memory bank.
2. **Document:** Switch to the "Magic Box" tab. Tell the system what you want to document (e.g., "Summarize my prompt engineering framework").
3. **Export:** Choose either "Create Obsidian Note" or "Generate GitHub Portfolio". The files will be saved directly to folders on your Desktop.

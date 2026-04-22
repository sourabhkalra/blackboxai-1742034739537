# Product Requirements Document (PRD)
## Project: Auto-Documenter Workspace (Second Brain)

### 1. Overview
The **Auto-Documenter Workspace** is a custom software application designed for a prompt/context engineer. It acts as a digital assistant that ingests raw, unstructured thoughts, files, and media, and automatically structures them into highly polished, professional documentation. It requires absolutely zero technical setup from the user.

### 2. Core Objectives
- **Zero Friction:** The user should not need to understand code, vector databases, or Git commands.
- **Automated Organization:** The system ingests raw inputs and automatically categorizes, connects, and structures them.
- **Professional Outputs:** Generates complete project structures ready for a GitHub portfolio and an organized folder system ready for Obsidian.

### 3. User Experience (UX)
The application will provide a simple, clean Web Interface that runs locally on the user's machine.
- **Input Area:** A large text box for raw brain dumps, and a drag-and-drop zone for files (PDFs, PPTs, Markdown, Images).
- **Processing:** The app silently extracts text from all documents and images. It saves these into a hidden "memory bank" (vector database) automatically.
- **Chat/Command Interface:** The user can type commands like *"What projects have I done?"* or *"Document my latest prompt engineering work."*
- **Output Generation:** The AI will produce a neatly formatted Markdown document or a full project folder.

### 4. Technical Architecture (Zero Setup)
- **Frontend/UI:** Built using Python and Streamlit. It opens in the browser but runs entirely locally.
- **AI Brain:** Connects automatically to **LM Studio** (which the user already runs locally). No API keys required.
- **Memory/Storage:** Uses an embedded SQLite/Chroma database. It lives inside the app folder and manages itself automatically. No installation or maintenance needed by the user.
- **File Parsing:** Uses built-in Python libraries to read PDFs, PPTs, and standard text formats.

### 5. Outputs
- **Obsidian Vault Folder:** The application will simply output files into a folder named "My_Organized_Notes" on the user's Desktop. The user can just open this folder in Obsidian.
- **GitHub Portfolio:** When requested, the app will generate a highly professional `README.md` and project folder.

---

### Key Decisions for the User (Choose 1 for each category)

#### Choice A: How do we handle Images/Screenshots?
Since you are dropping in screenshots, the system needs to read them.
- **Option 1 (Easiest for you):** Standard OCR. The app uses built-in text recognition. It will read the words in your screenshots but won't understand the "vibe" or context of the image. (Recommended for simplicity)
- **Option 2 (Smarter, but requires LM Studio setup):** Vision AI. You must load a "Vision-capable" model in LM Studio. The app will send the image to LM Studio to describe it in detail.

#### Choice B: How do we handle GitHub?
When the app generates a project portfolio, how should it reach GitHub?
- **Option 1 (Zero Setup):** The app creates a "Ready_For_GitHub" folder on your Desktop. You manually drag and drop these files into the GitHub website in your browser. (Highly Recommended to avoid setup).
- **Option 2 (Automated, requires 1-time setup):** You provide a GitHub Personal Access Token once. The app will automatically create repositories and push the files for you.

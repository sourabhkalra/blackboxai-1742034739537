import sys
import os

# Add the parent directory of 'app' to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import tempfile
from app.ingestion import process_file
from app.ai_core import add_to_memory, search_memory, get_all_memory, query_llm
from app.generators import export_to_obsidian, export_to_github

# Ensure directories exist
os.makedirs("data", exist_ok=True)
os.makedirs("exports", exist_ok=True)

st.set_page_config(page_title="Auto-Documenter Workspace", layout="wide")

st.title("🧠 Auto-Documenter Workspace")
st.markdown("Drop your raw thoughts, screenshots, and files here. The system will connect the dots and document them for you automatically.")

# --- Sidebar: System Status ---
st.sidebar.header("System Status")
st.sidebar.success("Local Brain Active (LM Studio Mode)")
st.sidebar.info("Vectors DB: Running Locally")

# --- Tab Layout ---
tab1, tab2 = st.tabs(["📥 Drop Zone (Ingest)", "🪄 Magic Box (Document)"])

with tab1:
    st.header("Feed the Brain")
    st.markdown("Upload files (PDF, PPTX, Images, Text) or just type your raw thoughts.")

    # Text input
    raw_text = st.text_area("Raw Thoughts / Links / Context", height=150, placeholder="I just learned about chain of thought prompting. The idea is...")
    if st.button("Save Thought"):
        if raw_text.strip():
            doc_id = add_to_memory(raw_text, metadata={"type": "raw_thought"})
            st.success("Thought saved to memory!")
        else:
            st.warning("Please type something first.")

    st.markdown("---")

    # File upload
    uploaded_files = st.file_uploader("Drop Files Here", accept_multiple_files=True)
    if st.button("Process Files"):
        if uploaded_files:
            for uploaded_file in uploaded_files:
                # Save uploaded file temporarily
                with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tmp_file:
                    tmp_file.write(uploaded_file.getvalue())
                    tmp_file_path = tmp_file.name

                with st.spinner(f"Extracting text from {uploaded_file.name}..."):
                    extracted_text = process_file(tmp_file_path)

                    if not extracted_text.startswith("Error") and extracted_text.strip():
                        # Save to Chroma DB
                        add_to_memory(extracted_text, metadata={"filename": uploaded_file.name})
                        st.success(f"Successfully processed and remembered: {uploaded_file.name}")
                    else:
                        st.error(f"Failed to extract meaningful text from {uploaded_file.name}")

                os.remove(tmp_file_path)
        else:
            st.warning("Please upload files first.")

with tab2:
    st.header("Document & Organize")
    st.markdown("Tell the AI what you want to create based on everything you've fed it.")

    command = st.text_input("What should we document?", placeholder="e.g., 'What prompt engineering projects have I done?' or 'Document my latest work on LLMs'")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Create Obsidian Note"):
            if command.strip():
                with st.spinner("Searching memory and structuring note..."):
                    # Retrieve relevant context
                    context = search_memory(command, n_results=5)
                    context_text = "\n\n".join(context) if context else "No deeply matching context found. I will use general knowledge."

                    # Generate file
                    file_path = export_to_obsidian(command, context_text)
                    st.success(f"✅ Success! Your note is ready for Obsidian.")
                    st.info(f"Saved to: `{file_path}`")
            else:
                st.warning("Please provide a topic or command.")

    with col2:
        if st.button("Generate GitHub Portfolio"):
            if command.strip():
                with st.spinner("Assembling GitHub project..."):
                    context = search_memory(command, n_results=10) # Grab more context for a full project
                    context_text = "\n\n".join(context) if context else "No deeply matching context found. I will use general knowledge."

                    project_name = command.replace(" ", "_").lower()
                    folder_path = export_to_github(project_name, context_text)
                    st.success(f"✅ Success! Your GitHub project is ready.")
                    st.info(f"Folder located at: `{folder_path}`")
                    st.markdown("👉 **Next Steps:** Drag and drop this folder into the GitHub website to publish your portfolio.")
            else:
                st.warning("Please provide a project name or description.")

import os
from datetime import datetime
from app.ai_core import query_llm

def get_desktop_path():
    """Returns the path to the user's desktop."""
    return os.path.join(os.path.expanduser('~'), 'Desktop')

def export_to_obsidian(topic, context_data):
    """
    Generates a structured Obsidian Markdown file and saves it locally.
    """
    prompt = f"""
    You are an expert organizer. The user wants to document the topic: "{topic}".
    Here is the raw context and data they provided or what we found in memory:

    {context_data}

    Create a highly structured, professional Markdown document. Use headers, bullet points, and clean formatting.
    Only output the raw Markdown content. Do not include introductory text like "Here is your document".
    """

    markdown_content = query_llm(prompt)

    # Define folder structure
    vault_path = os.path.join(get_desktop_path(), "My_Organized_Notes")
    os.makedirs(vault_path, exist_ok=True)

    # Clean filename
    safe_topic = "".join([c if c.isalnum() else "_" for c in topic])
    file_path = os.path.join(vault_path, f"{safe_topic}_{datetime.now().strftime('%Y%m%d%H%M')}.md")

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(markdown_content)

    return file_path


def export_to_github(project_name, context_data):
    """
    Generates a full project structure on the Desktop, ready to be dragged into GitHub.
    """
    # 1. Generate the main README
    readme_prompt = f"""
    You are an expert technical writer and portfolio builder.
    The user is a prompt/context engineer creating a project named: "{project_name}".
    Here is the raw context from their work:

    {context_data}

    Write a highly professional `README.md` file for this project's GitHub repository.
    Include standard sections: Overview, Features, Methodology (Prompting approach), and Outputs.
    Only output the raw Markdown content. Do not include conversational text.
    """

    readme_content = query_llm(readme_prompt)

    # Define GitHub folder structure
    safe_project_name = "".join([c if c.isalnum() else "_" for c in project_name])
    github_path = os.path.join(get_desktop_path(), "Ready_For_GitHub", safe_project_name)
    os.makedirs(github_path, exist_ok=True)

    # Save README
    readme_path = os.path.join(github_path, "README.md")
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(readme_content)

    # Save a raw context dump (proof of work)
    raw_path = os.path.join(github_path, "raw_context.txt")
    with open(raw_path, "w", encoding="utf-8") as f:
        f.write("--- RAW INPUTS & PROOF OF WORK ---\n\n" + context_data)

    return github_path

import os

def load_template(template_name: str) -> str:
    """
    Load a prompt template from the templates directory.

    Args:
        template_name (str): The name of the template file (without extension).
    Returns:
        str: The loaded prompt template.
    """
    file_path = os.path.abspath(__file__)
    index = file_path.find(__package__.replace('.', os.sep))
    project_root = file_path[:index]
    template_path = os.path.join(project_root, "../templates",f"{template_name}.txt")

    if not os.path.exists(template_path):
        raise FileNotFoundError(f"Template file '{template_name}.txt' not found in '{os.path.dirname(template_path)}'.")

    with open(template_path, 'r') as file:
        template_content = file.read()

    return template_content

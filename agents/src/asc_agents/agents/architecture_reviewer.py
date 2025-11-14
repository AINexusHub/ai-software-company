from asc_agents.utils.prompt_loader import load_template
from asc_agents.utils.model_loader import load_model
from langchain.agents import create_agent

def arch_reviewer_agent():
    """
    Create an architecture reviewer agent using the provided language model and prompt template.

    Returns:
        An instance of the architecture reviewer agent.
    """
    llm = load_model("deepseek-chat")
    system_prompt = load_template("architecture_review")


    agent = create_agent(
        model=llm,
        system_prompt=system_prompt
    )
    return agent

def invoke_arch_reviewer(architecture_doc: str):
    """
    Invoke the architecture reviewer agent with the provided architecture document.

    Args:
        architecture_doc (str): The architecture document to be reviewed.

    Returns:
        The response from the architecture reviewer agent.
    """
    agent = arch_reviewer_agent()
    response = agent.invoke(
        {
            "messages": [
                f"请审查以下架构文档，并提供详细的反馈和改进建议：\n{architecture_doc}"
            ]
        }
    )
    return response

if __name__ == "__main__":
    import os
    # Example architecture document
    example_doc_path = "~/code/ainexushub/AISC/docs/AI聊天架构.md"
    with open(os.path.expanduser(example_doc_path), 'r', encoding='utf-8') as file:
        architecture_doc = file.read()
    response = invoke_arch_reviewer(architecture_doc)
    print(response)
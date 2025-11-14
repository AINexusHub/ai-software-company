from langchain.agents import create_agent
from asc_agents.utils.prompt_loader import load_template, save_system_prompt_to_file
from asc_agents.utils.model_loader import load_model

def get_prompt_creator_agent():
    """
    Create a prompt creator agent using the provided language model and tools.

    Args:
        llm: The language model to be used by the agent.
        tools: A list of tools that the agent can utilize.
    Returns:
        An instance of the prompt creator agent.
    """
    agent = create_agent(
        model=load_model("deepseek-chat"),
        system_prompt=load_template("prompt_creator")
    )
    return agent

if __name__ == "__main__":
    agent = get_prompt_creator_agent()
    response = agent.invoke(
        {
            "messages": [
                """创建一个架构评审员的提示词，包含以下要求：
           1. 提示词应包含评审员的职责和任务描述。
           2. 提示词应明确评审的标准和关键点。
           3. 提示词应包含如何提供建设性反馈的指导。
           4. 提示词应简洁明了，易于理解和执行。
           """
           ]},
        )
    print(response)
    save_system_prompt_to_file("architecture_review", response["messages"][-1].content)
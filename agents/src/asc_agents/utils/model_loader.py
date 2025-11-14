from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os

def load_model(model_name: str=None, temperature: float = 0.7, max_tokens: int = 2048):
    """
    Load and initialize a language model based on the provided model name and parameters.

    Args:
        model_name (str): The name of the model to load.
        temperature (float): Sampling temperature to use.
        max_tokens (int): Maximum number of tokens to generate.

    Returns:
        An instance of the initialized language model.
    """
    load_dotenv("../../../.env")  # Load environment variables from .env file
    model_provider = None
    if model_name is None:
        model_name = "glm-4.6"
        from langchain_community.chat_models import ChatZhipuAI
        return ChatZhipuAI(model=model_name, temperature=temperature, max_tokens=max_tokens)
    llm = init_chat_model(model=model_name, model_provider=model_provider, temperature=temperature, max_tokens=max_tokens)
    return llm

if __name__ == "__main__":
    # Example usage
    model = load_model()
    print(f"Loaded model: {model}")
    for chunk in model.stream("Why do parrots have colorful feathers?"):
        print(chunk.text, end="|", flush=True)
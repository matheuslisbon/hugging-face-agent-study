
from smolagents import CodeAgent, LiteLLMModel
if __package__:
    from .tools import get_fuso, get_my_location, search_location
else:
    from tools import get_fuso, get_my_location, search_location
# Initialize a model (using Hugging Face Inference API)

model = LiteLLMModel(
    model_id="ollama_chat/qwen3:4b",
    api_base="http://localhost:11434",
    num_ctx=8192,
)

agent = CodeAgent(
    tools=[search_location, get_fuso, get_my_location],
    model=model,
    max_steps=1,
    
    
)

result = agent.run("What is the time zone of Tokyo?")
print(result)
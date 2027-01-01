
from smolagents import CodeAgent, GradioUI, LiteLLMModel
if __package__:
    from .tools import get_fuso, get_my_location, search_location
else:
    from tools import get_fuso, get_my_location, search_location
# Initialize a model (using Hugging Face Inference API)

model = LiteLLMModel(
    model_id="ollama_chat/qwen2:7b",
    api_base="http://localhost:11434",
    num_ctx=8192,
)

agent = CodeAgent(
    tools=[search_location, get_fuso, get_my_location],
    model=model,
    max_steps=6,                   # 3 é pouco para um modelo que erra o formato
    code_block_tags="markdown",    # aceita blocos ```python
    instructions=(
        "Sempre chame as ferramentas disponíveis para obter local e fuso. "
        "Nunca simule nem invente resultados. "
        "Responda em português. /no_think"
    ),
)


GradioUI(agent).launch()
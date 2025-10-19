from langchain_core.language_models import BaseLLM
from langchain_core.outputs import Generation, LLMResult
from typing import Optional, List, Mapping, Any
from openai import OpenAI

class NematronCoreLLM(BaseLLM):
    api_key: str
    model: str = "nvidia/nemotron-nano-9b-v2:free"
    base_url: str = "https://openrouter.ai/api/v1"

    @property
    def _llm_type(self) -> str:
        return "nemotron_openrouter"

    def _generate(
        self, 
        prompts: List[str], 
        stop: Optional[List[str]] = None,
        **kwargs: Any
    ) -> LLMResult:
        client = OpenAI(
            base_url=self.base_url,
            api_key=self.api_key
        )
        generations = []
        
        for prompt in prompts:
            completion = client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                stop=stop
            )
            output = completion.choices[0].message.content
            generations.append([Generation(text=output)])
        
        return LLMResult(generations=generations)

    @property
    def _identifying_params(self) -> Mapping[str, str]:
        return {"model": self.model}

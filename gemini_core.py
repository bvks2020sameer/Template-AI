from langchain_core.language_models import BaseLLM
from langchain_core.outputs import Generation, LLMResult
from typing import Optional, List, Mapping, Any
import google.genai as genai

class GoogleCoreLLM(BaseLLM):
    api_key: str
    model: str = "gemini-2.5-flash"

    @property
    def _llm_type(self) -> str:
        return "google_core_custom"

    def _generate(
        self, 
        prompts: List[str], 
        stop: Optional[List[str]] = None,
        **kwargs: Any
    ) -> LLMResult:
        client = genai.Client(api_key=self.api_key)
        generations = []
        
        for prompt in prompts:
            response = client.models.generate_content(
                model=self.model,
                contents=prompt,
                config={'stop_sequences': stop} if stop else None
            )
            generations.append([Generation(text=response.text)])
        
        return LLMResult(generations=generations)

    @property
    def _identifying_params(self) -> Mapping[str, str]:
        return {"model": self.model}
    


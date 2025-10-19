from gemini_core import GoogleCoreLLM
from nematron_core import NematronCoreLLM
from template import template
from api_bank import models_table
from langchain_core.runnables import RunnableLambda

class core(object):

    def __init__(self, lis):
        self.lis = lis
        self.models_table_obj = models_table()   

    def response(self):
        combined_chain = None
        
        for query in self.lis:
            if query['model'] == 'gemini':
                llm = GoogleCoreLLM(api_key=self.models_table_obj.retrive_api(query['model']))
            
            if query['model'] == 'nemotron':
                llm = NematronCoreLLM(api_key=self.models_table_obj.retrive_api(query['model']))
            
            prompt = template(query["instruction"], query["query"], query["format"])
            chain = prompt.format_query() | llm
            
            if combined_chain is None:
                combined_chain = chain
            else:
                # Convert LLM output (string) to dict for next prompt
                combined_chain = (
                    combined_chain | 
                    RunnableLambda(lambda x: {}) |  # Empty dict, since your template has static values
                    chain
                )
        
        result = combined_chain.invoke({})
        return result
    
    
Lis  = [
    {
        "model": "gemini",
        "instruction": "Summarize the following text in one line.",
        "query": "Explain the benefits of electric vehicles in simple language.",
        "format": "plain text"
    },
    {
        "model": "gemini",
        "instruction": "Summarize the following text in one line with focus on environmental impact and economic factors.",
        "query": "Explain the benefits of electric vehicles in simple language.",
        "format": "markdown"
    }
]

c = core(Lis)
print(c.response())
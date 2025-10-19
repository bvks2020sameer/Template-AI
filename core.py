from gemini_core import GoogleCoreLLM
from nematron_core import NematronCoreLLM
from template import template

class core(object):

    def __init__(self, lis):
        self.lis = lis
        self.models_table_obj = models_table()   

    def response(self):
        # Build the sequential chain by chaining with |
        combined_chain = None
        
        for query in self.lis:
            llm = GoogleCoreLLM(api_key=self.models_table_obj.retrive_api(query['model']))
            prompt = template(query["instruction"], query["query"], query["format"])
            chain = prompt | llm
            
            # Chain them sequentially
            if combined_chain is None:
                combined_chain = chain
            else:
                combined_chain = combined_chain | chain
        
        return combined_chain
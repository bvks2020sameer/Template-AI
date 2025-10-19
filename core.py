from gemini_core import GoogleCoreLLM
from nematron_core import NematronCoreLLM
from template import template
from api_bank import models_table

class core(object):

    def __init__(self, lis):
        self.lis = lis
        self.models_table_obj = models_table()   

    def response(self):
        
        combined_chain = None
        
        for query in self.lis:
            if query['model'] == 'gemini':
                llm = GoogleCoreLLM(api_key=self.models_table_obj.retrive_api(query['model']))

            if query['model'] == 'nematron':
                llm = NematronCoreLLM(api_key=self.models_table_obj.retrive_api(query['model']))

            prompt = template(query["instruction"], query["query"], query["format"])
            chain = prompt | llm
        
            if combined_chain is None:
                combined_chain = chain
            else:
                combined_chain = combined_chain | chain
        
        result = combined_chain.invoke({})
        return result
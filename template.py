from langchain_core.prompts import  ChatPromptTemplate
from langchain_text_splitters import TokenTextSplitter

class template(object):
    def __init__(self,instruction,query,Format):
        self.instruction = instruction
        self.query = query
        self.format = Format

    def format_query(self):

        splitter = TokenTextSplitter(chunk_size=3000, chunk_overlap=250)
        chunks = splitter.split_text(self.query)
        optimized_query = "\n\n".join(chunks)
        
        chatprompt = ChatPromptTemplate(
            [
            ("system", f"Role / Instruction: {self.instruction}"),
            ("human", f"Primary Query: {optimized_query}"),
            ("ai", f"Format the output as: {self.format}")
            ]
        )

        return chatprompt
    



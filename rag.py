from langchain_community.chat_models import ChatTongyi
import config_data as config
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from vector_store import VectorStoreService
from langchain_core.runnables import RunnablePassthrough,RunnableWithMessageHistory, RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from langchain_core.documents import Document
from langchain_community.embeddings import DashScopeEmbeddings
from file_history_store import get_history

def print_prompt(prompt):
    print(prompt.to_string())
    return prompt

class RagService(object):
    def __init__(self):
        
        self.model = ChatTongyi(model=config.chat_model_name)

        self.prompt = ChatPromptTemplate(
            [
                ('system',"以我提供的参考资料为主，回答用户的问题，参考资料：{context}"),
                MessagesPlaceholder(variable_name="history"),
                ("human","用户提问：{input}")
            ]
        )

        self.vector_service = VectorStoreService(embedding=DashScopeEmbeddings(model=config.embedding_model_name))

        self.chain = self._get_chain()
    
    def _get_chain(self):

        retriever = self.vector_service.get_retriever()
        
        def format_func(docs:list[Document]):
            if not docs:
                return "无相关参考资料"
            formatted_str = ''
            for doc in docs:
                formatted_str += f'文档片段：{doc.page_content},\n文档元数据{doc.metadata}\n\n'
            
            return formatted_str

        def format_for_retriever(value:dict) -> str:
            return value['input']

        def format_for_prompt_template(value):
            new_value = {}
            new_value['input'] = value['input']['input']
            new_value['context'] = value['context']
            new_value['history'] = value['input']['history']
            return new_value

        chain = {'input':RunnablePassthrough(),'context': RunnableLambda(format_for_retriever) | retriever | format_func} | RunnableLambda(format_for_prompt_template) | self.prompt | print_prompt | self.model | StrOutputParser()

        conversation_chain = RunnableWithMessageHistory(
            chain,
            get_history,
            input_messages_key='input',
            history_messages_key='history'
        )
        return conversation_chain

if __name__ == '__main__':
    session_config = {
        "configurable":{
            "session_id":"user_001",
        }
    }
    res = RagService().chain.invoke({"input":"针织毛衣如何保养"},session_config)
    print(res)
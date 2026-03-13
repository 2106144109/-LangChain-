import os
import config_data as config
import hashlib
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime

def check_md5(md5str:str):

    if not os.path.exists(config.md5_path):
        open(config.md5_path,"w",encoding="utf-8").close
        return False
    else:
        for line in open(config.md5_path,"r",encoding="utf-8").readlines():
            line = line.strip()
            if line == md5str:
                return True
    return False

def save_md5(md5str:str):
    with open(config.md5_path,"a",encoding="utf-8") as f:
        f.write(md5str + "\n")

def get_string_md5(input_str:str,encoding="utf-8"):
    str_bytes = input_str.encode(encoding=encoding)

    md5_obj = hashlib.md5()
    md5_obj.update(str_bytes)
    md5_hex = md5_obj.hexdigest()

    return md5_hex

class KnowledgeBaseService(object):
    def __init__(self):
        os.makedirs(name=config.persist_dictionary,exist_ok = True)
        self.chroma = Chroma(
            collection_name=config.collection_name,
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4"),
            persist_directory=config.persist_dictionary
        )
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size = config.chunk_size,
            chunk_overlap = config.chunk_overlap,
            separators = config.separators,
            length_function = len
        )
    
    def upload_by_str(self,data,filename):
        if check_md5(get_string_md5(data)):
            return "【失败】数据已存在在数据库中"
        if len(data) > config.max_split_char_number:
            knowledge_chunks = self.splitter.split_text(data)
        else:
            knowledge_chunks = [data]

        metadata = {
            "source":  filename,
            "create_time" : datetime.now().strftime("d/m/Y,H:MS"),
            "creator" : "mahexing"

        }

        self.chroma.add_texts(
            knowledge_chunks,
            metadatas=[metadata for _ in knowledge_chunks],
        )
        save_md5(get_string_md5(data))

        return "【成功】内容已成功存入向量数据库"


if __name__ == '__main__':
    service = KnowledgeBaseService()
    r = service.upload_by_str(
        "马和兴",
        "mahexing"
    )
    print(r)

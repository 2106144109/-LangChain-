md5_path = "md5_data"

persist_dictionary = "./chroma_data"
collection_name = "RAG"
chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n","\n",".","!","?"," ","","。","！","？"]
max_split_char_number = 100
k = 2

chat_model_name = 'qwen-plus'
embedding_model_name = 'text-embedding-v4'
session_config = {
    "configurable":{
        "session_id":"default_user",
    }
}
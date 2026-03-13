# RAG 本地知识库与智能问答系统

本项目是一个基于 LangChain 框架构建的检索增强生成（RAG）系统。系统接入了阿里云通义千问大模型（`qwen-plus`）与 DashScope 向量模型，采用 Chroma 作为本地向量数据库，并提供基于 Streamlit 的可视化界面，包含知识库构建与智能客服问答双入口。

## ✨ 核心特性

* **文本知识入库**：支持通过 Web 界面上传 `.txt` 文件，自动完成文本切分（Chunking）和向量化。
* **文件去重校验**：基于文件内容的 MD5 哈希值计算，避免相同文件被重复嵌入。
* **流式问答客服**：提供类似 ChatGPT 的 Web 对话界面，支持打字机效果的流式结果输出。
* **多轮对话记忆**：基于本地 JSON 文件持久化历史对话记录，支持具备上下文记忆的连续问答。
* **灵活配置**：集中化的参数配置，便于二次开发与调优。

## 📂 项目结构

```text
├── app_file_uploader.py  # Streamlit 界面 1：处理知识库文本上传与向量化
├── app_qa.py             # Streamlit 界面 2：智能客服问答交互与流式输出
├── config_data.py        # 全局配置项（模型名称、向量库路径、分块参数等）
├── file_history_store.py # 本地化历史对话记忆引擎，基于 JSON 读写
├── knowledge_base.py     # 知识库管理服务，包含文本拆分、MD5 校验及入库
├── rag.py                # RAG 核心问答链（Chain），整合检索器与大模型
├── vector_store.py       # 向量数据库服务封装，提供数据检索（Retriever）接口
├── chroma_data/          # 本地 Chroma 向量数据库持久化目录 (运行时生成)
├── chat_history/         # 多轮对话历史记录存储目录 (运行时生成)
└── md5_data              # 存放已上传文件 MD5 哈希值的记录文件 (运行时生成)

```

## 🛠️ 快速开始

### 1. 环境准备

安装主要依赖：

```bash
pip install langchain langchain-chroma langchain-community langchain-core dashscope streamlit

```

### 2. 配置 API Key

配置阿里云大模型服务的环境变量：

```bash
export DASHSCOPE_API_KEY="你的通义千问API_KEY"

```

*(Windows 用户请使用 `set DASHSCOPE_API_KEY="你的通义千问API_KEY"`)*

### 3. 运行服务

系统提供两个独立的前端入口，可根据需求在终端启动：

**入口一：启动知识库文件上传服务**

```bash
streamlit run app_file_uploader.py

```

**入口二：启动智能客服问答交互界面**

```bash
streamlit run app_qa.py

```

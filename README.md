# RAGagent 🚀

RAGagent 是一个基于 Python 的项目，该项目利用检索增强生成（RAG）技术，实现对本地文档的智能查询与交互。它提供了一个能够理解自然语言查询的智能代理，并利用向量数据库和语言模型从各种文档格式（如 PDF、DOCX）中检索相关信息。

## 功能 ⚡

*   **文档摄入 (Document Ingestion)**: 加载并处理多种格式的文档（PDF、DOCX）。
*   **向量化 (Vectorization)**: 将文档内容嵌入到向量空间中，以实现高效的相似性搜索。
*   **智能代理 (Intelligent Agent)**: 一个由 RAG 技术驱动的代理，能够根据摄入的文档回答问题。
*   **可定制的 LLM**: 支持集成 OpenAI 的聊天模型，并可通过环境变量进行配置。
*   **灵活的工具集 (Flexible Tooling)**: 包含用于管理 RAG 流程的自定义工具。

## 技术栈 📦

*   **Python**: 主要编程语言。
*   **LangChain**: 用于开发语言模型驱动应用程序的框架。
    *   `langchain_chroma`: 用于向量存储的 ChromaDB 集成。
    *   `langchain_core`: LangChain 的核心组件。
    *   `langchain_huggingface`: Hugging Face 模型集成（嵌入）。
    *   `langchain_openai`: OpenAI 模型集成。
    *   `langchain_text_splitters`: 用于将文本分割成块的工具。
    *   `langchain_unstructured`: 用于加载和解析非结构化文档。
*   **python-dotenv**: 用于管理环境变量。
*   **ChromaDB**: 一个开源的嵌入式数据库。

## 安装 🛠️

1.  **克隆仓库**:
    ```bash
    git clone https://github.com/Hert2/RagAgent.git
    cd RAGagent
    ```

2.  **创建虚拟环境 (推荐)**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # Windows 用户使用 `venv\Scripts\activate`
    ```

3.  **安装依赖**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **设置环境变量**:
    在项目根目录创建一个 `.env` 文件，并添加你的 API 密钥和模型配置。

    ```dotenv
    # .env 文件
    MODEL_ID=gpt-3.5-turbo # 或你想要的 OpenAI 模型
    API_KEY=your_openai_api_key
    BASE_URL=https://api.openai.com/v1 # 如果适用，也可以指定自定义 API 基础 URL
    ```

## 使用方法 ▶️

### 使用代理查询文档

一旦向量数据库初始化完成，你就可以使用 RAG 代理来提问。

```python
# src/run.py
from agent.RagAgent import agent

if __name__ == "__main__":
    query = "文件中，母亲在信封背面写的那句话是什么"
    message = {"role": "user", "content": query}
    ans = agent.invoke({"messages": [message]})
    print(ans)
    print(ans['messages'][-1].content)
```

运行此脚本，请执行：
```bash
python src/run.py
```
## 项目结构 📂

```
RAGagent/
├── .env                  # Environment variables
├── requirements.txt      # Project dependencies
└── src/
    ├── agent/            # Agent-related code
    │   └── RagAgent.py   # RAG Agent implementation
    ├── doc/              # Sample documents for ingestion
    │   ├── 最后一碗面.docx
    │   └── 藏起来的信.pdf
    ├── temp/              # Sample documents for ingestion
    │   ├── 最后一碗面_doc.pkl
    │   └── 藏起来的信_doc.pkl
    ├── run.py            # Script to run the agent and query documents
    ├── temp/             # Temporary files (e.g., vector store cache)
    └── tool/             # Custom tools for the RAG pipeline
        └── RagTools.py   # Implementation of RAG-specific tools
```

## 配置 ⚙️

该项目依赖环境变量来配置语言模型（LLM）及其访问权限。请确保在根目录下有一个 .env 文件，并包含以下变量：
MODEL_ID: OpenAI 聊天模型的标识符（例如 gpt-3.5-turbo, gpt-4）。
API_KEY: 你的 OpenAI API 密钥。
BASE_URL: OpenAI API 的基础 URL。如果你使用的是自定义端点（例如本地 LLM 服务器），请在此处指定。

## 贡献指南 🤝

欢迎贡献！请遵循以下步骤：
Fork 该仓库。
为你的新功能创建一个新分支 (git checkout -b feature/your-feature-name)。
进行修改并提交 (git commit -am 'Add some feature')。
推送到该分支 (git push origin feature/your-feature-name)。
发起一个 Pull Request。
请确保你的代码遵循项目的风格指南，并包含相关的测试。

## License 📄

该项目采用 MIT 许可证 - 详情请参阅 LICENSE 文件。

    
# RAGagent 🚀

RAGagent is a Python-based project that leverages Retrieval Augmented Generation (RAG) to enable intelligent querying and interaction with local documents. It provides an agent capable of understanding natural language queries and retrieving relevant information from various document formats (e.g., PDF, DOCX) using a vector store and a language model.

## Features ⚡

*   **Document Ingestion**: Load and process documents from various formats (PDF, DOCX).
*   **Vectorization**: Embed document content into a vector space for efficient similarity search.
*   **Intelligent Agent**: A RAG-powered agent that can answer questions based on the ingested documents.
*   **Customizable LLM**: Supports integration with OpenAI's chat models, configurable via environment variables.
*   **Flexible Tooling**: Includes custom tools for managing the RAG pipeline.

## Tech Stack 📦

*   **Python**: The primary programming language.
*   **LangChain**: A framework for developing applications powered by language models.
    *   `langchain_chroma`: ChromaDB integration for vector storage.
    *   `langchain_core`: Core components of LangChain.
    *   `langchain_huggingface`: Hugging Face model integrations (embeddings).
    *   `langchain_openai`: OpenAI model integrations.
    *   `langchain_text_splitters`: Tools for splitting text into chunks.
    *   `langchain_unstructured`: For loading and parsing unstructured documents.
*   **python-dotenv**: For managing environment variables.
*   **ChromaDB**: An open-source embedding database.

## Installation 🛠️

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Hert2/RagAgent.git
    cd RAGagent
    ```

2.  **Create a virtual environment (recommended)**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables**:
    Create a `.env` file in the root directory of the project and add your API keys and model configuration.

    ```dotenv
    # .env file
    MODEL_ID=gpt-3.5-turbo # or your desired OpenAI model
    API_KEY=your_openai_api_key
    BASE_URL=https://api.openai.com/v1 # or your custom API base URL if applicable
    ```

## Usage ▶️

### Querying Documents with the Agent

Once the vector store is initialized, you can use the RAG agent to ask questions.

```python
# src/run.py
from agent.RagAgent import agent

if __name__ == "__main__":
    query = "文件中，母亲在信封背面写的那句话是什么"
    message = {"role": "user", "content": query}
    ans = agent.invoke({"messages": [message]})
    print(ans)
    print(ans['messages'][-1].content)
```

To run this, execute:
```bash
python src/run.py
```

## Project Structure 📂

```
RAGagent/
├── .env                  # Environment variables
├── requirements.txt      # Project dependencies
└── src/
    ├── agent/            # Agent-related code
    │   └── RagAgent.py   # RAG Agent implementation
    ├── doc/              # Sample documents for ingestion
    │   ├── 最后一碗面.docx
    │   └── 藏起来的信.pdf
    ├── temp/              # Sample documents for ingestion
    │   ├── 最后一碗面_doc.pkl
    │   └── 藏起来的信_doc.pkl
    ├── run.py            # Script to run the agent and query documents
    ├── temp/             # Temporary files (e.g., vector store cache)
    └── tool/             # Custom tools for the RAG pipeline
        └── RagTools.py   # Implementation of RAG-specific tools
```

## Configuration ⚙️

The project relies on environment variables to configure the Language Model (LLM) and its access. Ensure you have a `.env` file in the root directory with the following variables:

*   `MODEL_ID`: The identifier for the OpenAI chat model (e.g., `gpt-3.5-turbo`, `gpt-4`).
*   `API_KEY`: Your OpenAI API key.
*   `BASE_URL`: The base URL for the OpenAI API. If you are using a custom endpoint (like a local LLM server), specify it here.

## Contributing 🤝

Contributions are welcome! Please follow these steps:

1.  Fork the repository.
2.  Create a new branch for your feature (`git checkout -b feature/your-feature-name`).
3.  Make your changes and commit them (`git commit -am 'Add some feature'`).
4.  Push to the branch (`git push origin feature/your-feature-name`).
5.  Open a Pull Request.

Please ensure your code follows the project's style guidelines and includes relevant tests.

## License 📄

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

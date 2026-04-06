from langchain_text_splitters import RecursiveCharacterTextSplitter
import   shutil , os , pickle
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_unstructured import UnstructuredLoader
from langchain_core.documents import Document
from langchain_core.tools import tool

from dotenv import load_dotenv
load_dotenv()

class RagTool:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-zh-v1.5")
        self.persist_directory = "./chroma_db"
        
    def merge_with_titles(self,docs):
        """
        按标题合并文档。如果没有任何标题，则将所有内容合并成一个 Document。
        合并时会保留原始元数据（取第一个相关文档的元数据）。
        """
        merged = []
        current_title = None
        current_content = []
        current_metadata = {}  # 暂存当前合并块的元数据
        has_any_title = False

        for doc in docs:
            category = doc.metadata.get('category', '')
            is_title = (category == 'Title' or category == 'Section-header')

            if is_title:
                has_any_title = True
                # 保存上一个标题块
                if current_title is not None and current_content:
                    merged_text = current_title + "\n\n" + "\n\n".join(current_content)
                    # 使用之前记录的元数据（第一个非标题文档的元数据）
                    merged_doc = Document(
                        page_content=merged_text,
                        metadata={**current_metadata, 'title': current_title}
                    )
                    merged.append(merged_doc)
                # 开始新标题块，重置内容和元数据
                current_title = doc.page_content
                current_content = []
                current_metadata = {}  # 等待后续非标题文档来填充元数据
            else:
                # 非标题内容：收集文本，并尽量保留元数据（取第一个非标题文档的元数据）
                if not current_metadata and doc.metadata:
                    current_metadata = doc.metadata.copy()
                current_content.append(doc.page_content)

        # 处理最后一个标题块
        if current_title is not None and current_content:
            merged_text = current_title + "\n\n" + "\n\n".join(current_content)
            merged_doc = Document(
                page_content=merged_text,
                metadata={**current_metadata, 'title': current_title}
            )
            merged.append(merged_doc)

        # 如果没有检测到任何标题，则将整个文档合并成一个 Document，并保留第一个文档的元数据
        if not has_any_title:
            full_text = "\n\n".join([doc.page_content for doc in docs])
            first_metadata = docs[0].metadata.copy() if docs else {}
            first_metadata['merged_no_title'] = True  # 标记为无标题合并
            return [Document(page_content=full_text, metadata=first_metadata)]

        return merged
    
    def parser_doc(self):
        doc_dir = os.path.join(os.path.dirname(__file__), '..', 'doc')  # 相对于当前脚本的路径
        filenames = os.listdir(doc_dir)
        print(f"检索到文件：{filenames}")
        return filenames
            
    def loader_file(self,pkl_path,file_path):
        if os.path.exists(pkl_path):
            print("已存在解析结果，跳过解析。如需重新解析，请删除文件:", pkl_path)
        else:    
            loader = UnstructuredLoader(
                file_path=file_path,
                api_key=os.getenv("UNSTRUCTURED_API_KEY"),
                mode="elements",
                strategy="hi_res",
                partition_via_api=True,
            )
            docs = loader.load()   # 得到 List[Document]
            # 保存到文件
            
            with open(pkl_path, "wb") as f:
                pickle.dump(docs, f)
            
    def split_doc(self,merge_docs):
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=int(os.getenv("CHUNK_SIZE")), chunk_overlap=int(os.getenv("CHUNK_OVERLAP")))
        texts = text_splitter.split_documents(merge_docs)
        return texts
    
    def build_vectorstore(self,texts,):
        vectorstore = Chroma.from_documents(
            documents=texts,
            embedding=self.embeddings,
            persist_directory=self.persist_directory
        )
        return vectorstore
    
    def exam_vectorstore(self,vectorstore):
        all_data = vectorstore.get()   # 获取所有数据

        print("文档数量:", len(all_data['ids']))
        for i, doc_id in enumerate(all_data['ids']):
            print("-" * 20 + f"第{i+1}个文档" + "-" * 20 )
            print(f"ID: {doc_id}")
            print(f"内容: {all_data['documents'][i]}")
            print(f"元数据: {all_data['metadatas'][i]}")

    def vectorstore(self):
        if os.path.exists(self.persist_directory):
            shutil.rmtree(self.persist_directory)  # 递归删除目录及其所有内容
        filenames=self.parser_doc()
        for i in range(len(filenames)):
            pkl_path='src\\temp\\'+ os.path.splitext(filenames[i])[0]+ "_doc.pkl"
            file_path = 'src\\doc\\'+filenames[i] 
            self.loader_file(pkl_path,file_path)
            print(f"文档：{filenames[i]}解析完成，结果已保存至 {pkl_path}")
            with open(pkl_path, "rb") as f:
                doc = pickle.load(f)
            print(f"文档：{filenames[i]} 成功加载 {len(doc)} 个文档")
            # for i in range(len(doc)):
            #     print(f"第{i+1}个：" +doc[i].page_content)
            merged_doc=self.merge_with_titles(doc)
            print(f"合并后得到了 {len(merged_doc)} 个文档")
            # for i in range(len(merged_doc)):
            #     print(f"第{i+1}个：" + merged_doc[i].page_content+"\n")
            split_docs=self.split_doc(merged_doc)
            print(f"分割后得到了 {len(split_docs)} 个文档")
            # for i in range(len(split_docs)):
            #     print(f"第{i+1}个：" + split_docs[i].page_content+"\n")
            vectorstore=self.build_vectorstore(split_docs)
        # self.exam_vectorstore(vectorstore)
        return vectorstore

@tool
def file_search(query:str) ->str:
    """通过RAG技术，检索文件，辅助回答用户的问题"""
    RagTools=RagTool()
    vectorstore=RagTools.vectorstore()
    docs = vectorstore.similarity_search(query, k=int(os.getenv("TOP_K")))
    context_parts = []
    for doc in docs:
        meta = doc.metadata
        content = doc.page_content
        part = f"来源：{meta.get('title', '未知')} 第{meta.get('page_number', '?')}页\n{content}"
        context_parts.append(part)
    context = "\n\n".join(context_parts)
    print(f"检索到的内容：{context}")
    return context
"""
Chroma 向量数据库示例工程
演示如何使用 Chroma 进行向量存储、检索和管理

支持多种嵌入函数：
- default: 使用本地模型（首次运行需要下载 ~79MB）
- openai: 使用 OpenAI API（需要 API key）
- simple: 简化演示模式
"""

import chromadb
from chromadb.config import Settings
from chromadb.utils import embedding_functions
import os
from typing import Optional


class ChromaDBManager:
    """Chroma 数据库管理类"""

    def __init__(self, persist_directory="./chroma_data", embedding_mode="default", openai_api_key=None):
        """
        初始化 Chroma 客户端

        Args:
            persist_directory: 数据持久化存储路径
            embedding_mode: 嵌入模式 ("default", "openai", "simple")
            openai_api_key: OpenAI API 密钥（embedding_mode="openai" 时需要）
        """
        self.client = chromadb.PersistentClient(
            path=persist_directory,
            settings=Settings(
                anonymized_telemetry=False,
                allow_reset=True
            )
        )
        self.collection = None
        self.embedding_function = self._get_embedding_function(embedding_mode, openai_api_key)

    def _get_embedding_function(self, mode, api_key):
        """获取嵌入函数"""
        if mode == "openai":
            if not api_key:
                raise ValueError("OpenAI 模式需要提供 API key")
            return embedding_functions.OpenAIEmbeddingFunction(
                api_key=api_key,
                model_name="text-embedding-3-small"
            )
        elif mode == "simple":
            # 使用简单的嵌入函数，不需要下载模型
            return SimpleEmbeddingFunction()
        else:
            # 使用默认的本地嵌入函数（会下载模型）
            return None  # Chroma 会使用默认的

    def create_collection(self, name="documents", metadata=None):
        """
        创建或获取集合

        Args:
            name: 集合名称
            metadata: 集合元数据

        Returns:
            collection: Chroma 集合对象
        """
        try:
            # 尝试删除已存在的集合（可选）
            # self.client.delete_collection(name)
            pass
        except Exception:
            pass

        # 使用指定的嵌入函数
        self.collection = self.client.get_or_create_collection(
            name=name,
            metadata=metadata or {"description": "文档集合"},
            embedding_function=self.embedding_function
        )
        print(f"✓ 集合 '{name}' 创建成功")
        return self.collection

    def add_documents(self, documents, ids=None, metadatas=None):
        """
        添加文档到集合

        Args:
            documents: 文档列表
            ids: 文档ID列表（可选，自动生成）
            metadatas: 元数据列表（可选）
        """
        if ids is None:
            ids = [f"doc_{i}" for i in range(len(documents))]

        self.collection.add(
            documents=documents,
            ids=ids,
            metadatas=metadatas
        )
        print(f"✓ 添加 {len(documents)} 个文档")

    def query_documents(self, query_text, n_results=3, where=None):
        """
        查询相似文档

        Args:
            query_text: 查询文本
            n_results: 返回结果数量
            where: 过滤条件（元数据过滤）

        Returns:
            查询结果
        """
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results,
            where=where
        )
        return results

    def update_document(self, doc_id, document=None, metadata=None):
        """
        更新文档

        Args:
            doc_id: 文档ID
            document: 新的文档内容
            metadata: 新的元数据
        """
        self.collection.update(
            ids=[doc_id],
            documents=[document] if document else None,
            metadatas=[metadata] if metadata else None
        )
        print(f"✓ 文档 '{doc_id}' 更新成功")

    def delete_document(self, doc_id):
        """
        删除文档

        Args:
            doc_id: 文档ID
        """
        self.collection.delete(ids=[doc_id])
        print(f"✓ 文档 '{doc_id}' 删除成功")

    def get_collection_stats(self):
        """获取集合统计信息"""
        count = self.collection.count()
        print(f"📊 集合统计：")
        print(f"   - 文档总数：{count}")
        return count

    def list_all_collections(self):
        """列出所有集合"""
        collections = self.client.list_collections()
        print(f"📚 所有集合：")
        for col in collections:
            print(f"   - {col.name}: {col.count()} 个文档")


def main():
    """主函数 - 演示 Chroma 的完整使用流程"""

    print("=" * 50)
    print("Chroma 向量数据库示例")
    print("=" * 50)

    # 1. 初始化管理器
    manager = ChromaDBManager(persist_directory="./chroma_data")

    # 2. 创建集合
    collection = manager.create_collection(
        name="tech_docs",
        metadata={"topic": "技术文档"}
    )

    # 3. 添加示例文档
    documents = [
        "Python 是一种高级编程语言，以其简洁和可读性著称",
        "Chroma 是一个开源的向量数据库，用于构建 AI 应用",
        "机器学习是人工智能的一个分支，专注于从数据中学习",
        "JavaScript 是 Web 开发的核心技术之一",
        "向量数据库专门用于存储和检索高维向量数据",
        "深度学习使用神经网络来模拟人脑的学习过程"
    ]

    metadatas = [
        {"category": "编程语言", "year": 2024},
        {"category": "数据库", "year": 2024},
        {"category": "AI", "year": 2024},
        {"category": "编程语言", "year": 2024},
        {"category": "数据库", "year": 2024},
        {"category": "AI", "year": 2024}
    ]

    manager.add_documents(
        documents=documents,
        metadatas=metadatas
    )

    # 4. 查看统计信息
    manager.get_collection_stats()

    print("\n" + "=" * 50)
    print("查询示例")
    print("=" * 50)

    # 5. 查询示例
    queries = [
        "什么是 AI？",
        "数据库相关的技术",
        "编程相关的内容"
    ]

    for query in queries:
        print(f"\n🔍 查询：{query}")
        results = manager.query_documents(query, n_results=2)

        for i, (doc, distance, metadata) in enumerate(zip(
            results['documents'][0],
            results['distances'][0],
            results['metadatas'][0]
        ), 1):
            print(f"   {i}. {doc}")
            print(f"      相似度：{1 - distance:.4f}")
            print(f"      分类：{metadata.get('category', 'N/A')}")

    # 6. 元数据过滤查询
    print("\n" + "=" * 50)
    print("元数据过滤查询")
    print("=" * 50)

    print("\n🔍 查询：只搜索 '数据库' 分类")
    results = manager.query_documents(
        "技术文档",
        n_results=3,
        where={"category": "数据库"}
    )

    for i, doc in enumerate(results['documents'][0], 1):
        print(f"   {i}. {doc}")

    # 7. 更新文档
    print("\n" + "=" * 50)
    print("更新文档")
    print("=" * 50)

    manager.update_document(
        "doc_0",
        document="Python 是一种广泛使用的高级编程语言，特别适合数据科学和 AI 开发"
    )

    # 8. 验证更新
    print("\n🔍 验证更新：")
    results = manager.query_documents("Python 编程", n_results=1)
    print(f"   {results['documents'][0][0]}")

    # 9. 列出所有集合
    print("\n" + "=" * 50)
    manager.list_all_collections()

    print("\n" + "=" * 50)
    print("✓ 演示完成！数据已持久化到 ./chroma_data 目录")
    print("=" * 50)


class SimpleEmbeddingFunction(embedding_functions.EmbeddingFunction):
    """
    简单的嵌入函数，基于字符哈希
    不需要下载模型，适合快速演示
    """

    def __call__(self, texts):
        import numpy as np
        embeddings = []
        for text in texts:
            # 简单的字符编码作为嵌入向量（仅用于演示）
            # 将文本转换为固定长度的向量
            vector = [0] * 384  # 与默认模型维度相同
            for i, char in enumerate(text[:384]):
                vector[i] = ord(char) / 255.0
            embeddings.append(vector)
        return np.array(embeddings)


def simple_demo():
    """简化版演示 - 不需要下载模型"""
    print("=" * 50)
    print("Chroma 向量数据库 - 快速演示模式")
    print("=" * 50)

    # 使用简单模式
    manager = ChromaDBManager(
        persist_directory="./chroma_data_simple",
        embedding_mode="simple"
    )

    collection = manager.create_collection(
        name="quick_demo",
        metadata={"mode": "simple"}
    )

    # 添加文档
    documents = [
        "Python 是一种编程语言",
        "Java 是一种编程语言",
        "苹果是一种水果",
        "香蕉是一种水果"
    ]

    manager.add_documents(documents)
    manager.get_collection_stats()

    # 查询
    print("\n🔍 查询：编程")
    results = manager.query_documents("编程语言", n_results=2)
    for i, doc in enumerate(results['documents'][0], 1):
        print(f"   {i}. {doc}")

    print("\n✓ 快速演示完成！")


if __name__ == "__main__":
    import sys

    # 检查命令行参数
    if len(sys.argv) > 1 and sys.argv[1] == "--simple":
        simple_demo()
    else:
        print("提示：使用 'python chroma_db.py --simple' 跳过模型下载")
        print("首次运行需要下载约 79MB 的嵌入模型...\n")
        main()

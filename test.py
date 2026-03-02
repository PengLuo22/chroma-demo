"""
Chroma 测试代码
快速验证功能
"""

from chroma_db import ChromaDBManager


def test_basic():
    """测试基本功能"""
    print("=" * 50)
    print("测试 Chroma 基本功能")
    print("=" * 50)

    # 创建管理器
    manager = ChromaDBManager(embedding_mode="simple")

    # 创建集合
    manager.create_collection("test")
    print("✓ 创建集合")

    # 添加文档
    docs = ["测试文档1", "测试文档2", "测试文档3"]
    manager.add_documents(docs)
    print(f"✓ 添加 {len(docs)} 个文档")

    # 查询
    results = manager.query_documents("测试", n_results=2)
    print(f"✓ 查询返回 {len(results['documents'][0])} 个结果")

    # 统计
    count = manager.collection.count()
    print(f"✓ 集合共有 {count} 个文档")

    print("\n" + "=" * 50)
    print("✓ 所有测试通过")
    print("=" * 50)


if __name__ == "__main__":
    test_basic()

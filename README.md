# Chroma 向量数据库示例

极简的 Chroma 向量数据库 Python 示例。

## 高效使用 Chroma

### 1. 选择合适的嵌入模式

```python
from chroma_db import ChromaDBManager

# 开发/测试：使用 simple 模式（无需下载模型）
manager = ChromaDBManager(embedding_mode="simple")

# 生产环境：使用 default 或 openai（语义理解更好）
manager = ChromaDBManager(embedding_mode="default")
# 或
manager = ChromaDBManager(embedding_mode="openai", openai_api_key="your-key")
```

### 2. 批量操作优化

```python
# ✅ 推荐：批量添加
manager.add_documents([doc1, doc2, doc3, ...])

# ❌ 避免：逐个添加
manager.add_documents([doc1])
manager.add_documents([doc2])
```

### 3. 使用元数据过滤

```python
# 添加时带元数据
manager.add_documents(
    documents=[...],
    metadatas=[
        {"category": "tech", "year": 2024},
        {"category": "tech", "year": 2023}
    ]
)

# 查询时过滤
results = manager.query_documents(
    "编程",
    where={"category": "tech"}  # 只搜索 tech 分类
)
```

### 4. 合理设置结果数量

```python
# 根据需求设置返回数量
manager.query_documents("查询", n_results=5)   # 推荐：3-10 个
manager.query_documents("查询", n_results=100) # 避免：过多结果
```

### 5. 数据持久化策略

```python
# 开发环境：使用内存或临时目录
manager = ChromaDBManager(persist_directory="./temp_data")

# 生产环境：使用专用持久化目录
manager = ChromaDBManager(persist_directory="/data/chroma")
```

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 运行示例
python chroma_db.py --simple

# 运行测试
python test.py
```

## 核心用法

```python
from chroma_db import ChromaDBManager

# 1. 创建管理器
manager = ChromaDBManager(embedding_mode="simple")

# 2. 创建集合并添加数据
manager.create_collection("docs")
manager.add_documents([
    "Python 是一种编程语言",
    "JavaScript 用于 Web 开发"
])

# 3. 搜索
results = manager.query_documents("编程", n_results=2)

# 4. 更新/删除
manager.update_document("doc_0", document="新内容")
manager.delete_document("doc_0")
```

## 项目文件

| 文件 | 说明 |
|------|------|
| `chroma_db.py` | 核心管理类 |
| `chroma_view.py` | 数据查看器 |
| `test.py` | 测试代码 |

## 查看数据

```bash
# 列出集合
python chroma_view.py list

# 查看内容
python chroma_view.py view test_data

# 导出数据
python chroma_view.py export test_data
```

## 性能优化建议

1. **批量操作**：一次添加多个文档，而非循环添加
2. **元数据过滤**：在查询时使用元数据过滤，减少搜索范围
3. **合理分页**：控制返回结果数量，避免内存浪费
4. **选择嵌入模式**：根据场景选择合适的嵌入模式
5. **持久化策略**：生产环境使用专用数据目录

## 参考资源

- [Chroma 官方文档](https://docs.trychroma.com/)
- [Chroma GitHub](https://github.com/chroma-core/chroma)

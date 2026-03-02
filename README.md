# Chroma 向量数据库示例

极简的 Chroma 向量数据库 Python 示例。

## 📁 项目结构

```
chroma-demo/
├── chroma_db.py          # 核心管理类
├── chroma_view.py        # 数据查看器
├── test.py               # 测试代码
└── requirements.txt      # 依赖
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行示例

```bash
# 快速演示（无需下载模型）
python chroma_db.py --simple

# 完整演示
python chroma_db.py
```

### 3. 查看数据

```bash
# 列出所有集合
python chroma_view.py list

# 查看集合内容
python chroma_view.py view test_data

# 导出为 JSON
python chroma_view.py export test_data
```

### 4. 运行测试

```bash
python test.py
```

## 💻 使用示例

```python
from chroma_db import ChromaDBManager

# 创建管理器（使用简单模式）
manager = ChromaDBManager(embedding_mode="simple")

# 创建集合并添加文档
manager.create_collection("my_docs")
manager.add_documents([
    "Python 是一种编程语言",
    "JavaScript 用于 Web 开发"
])

# 搜索文档
results = manager.query_documents("编程", n_results=2)
print(results['documents'])
```

## 🔧 嵌入模式

| 模式 | 说明 | 速度 | 效果 |
|------|------|------|------|
| `simple` | 字符哈希 | 🚀 快 | ⚠️ 一般 |
| `default` | 本地模型 | 🐌 慢 | ✅ 好 |
| `openai` | OpenAI API | 🚀 快 | ✅ 最佳 |

## 📚 更多文档

- [Chroma 官方文档](https://docs.trychroma.com/)
- [Chroma GitHub](https://github.com/chroma-core/chroma)

"""
Chroma 简单查看器
一个文件搞定所有可视化功能
"""

import sys
import os
from chroma_db import ChromaDBManager
from tabulate import tabulate
import json


class SimpleViewer:
    """简单的 Chroma 查看器"""

    def __init__(self, data_dir="./chroma_data_simple"):
        self.manager = ChromaDBManager(
            persist_directory=data_dir,
            embedding_mode="simple"
        )

    def list_collections(self):
        """列出集合"""
        collections = self.manager.client.list_collections()
        data = [[col.name, col.count()] for col in collections]
        print(tabulate(data, headers=["名称", "文档数"], tablefmt="grid"))

    def view_collection(self, name):
        """查看集合"""
        try:
            collection = self.manager.client.get_collection(name)
            result = collection.get()
            for i, (doc_id, doc) in enumerate(zip(result['ids'], result['documents']), 1):
                print(f"{i}. [{doc_id}] {doc}")
        except Exception as e:
            print(f"错误: {e}")

    def export(self, name, filename=None):
        """导出集合"""
        if not filename:
            filename = f"{name}.json"

        try:
            collection = self.manager.client.get_collection(name)
            result = collection.get()

            data = {
                "collection": name,
                "count": len(result['ids']),
                "documents": [
                    {"id": doc_id, "text": doc}
                    for doc_id, doc in zip(result['ids'], result['documents'])
                ]
            }

            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"✓ 已导出到 {filename}")
        except Exception as e:
            print(f"错误: {e}")


if __name__ == "__main__":
    viewer = SimpleViewer()

    if len(sys.argv) < 2:
        print("用法:")
        print("  python chroma_view.py list              # 列出集合")
        print("  python chroma_view.py view <名称>       # 查看集合")
        print("  python chroma_view.py export <名称>     # 导出集合")
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == "list":
        viewer.list_collections()
    elif cmd == "view" and len(sys.argv) > 2:
        viewer.view_collection(sys.argv[2])
    elif cmd == "export" and len(sys.argv) > 2:
        filename = sys.argv[3] if len(sys.argv) > 3 else None
        viewer.export(sys.argv[2], filename)
    else:
        print("未知命令")

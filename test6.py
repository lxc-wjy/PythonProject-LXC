from pathlib import Path

# 1. 创建路径对象
file_path = Path("config/user.json")
folder_path = Path("data/")

# 2. 自动创建文件夹，不存在就新建
folder_path.mkdir(exist_ok=True, parents=True)

# 3. 判断文件/文件夹是否存在
print(file_path.exists())
print(file_path.is_file())

# 4. 拼接路径，跨Windows/Mac/Linux兼容
new_file = folder_path / "log.txt"

# 5. 遍历文件夹内所有文件
for f in folder_path.iterdir():
    print(f.name)

# 写入文本
with open("demo.txt", "w", encoding="utf-8") as f:
    f.write("Day4 文件读写练习\n第二行内容")

# 读取全部文本
with open("demo.txt", "r", encoding="utf-8") as f:
    content = f.read()
print(content)

# 逐行读取大文件（节省内存）
with open("demo.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())

import json
from pathlib import Path

# 存储字典数据到本地json文件
user_data = {"name": "小明", "age": 22, "hobby": ["编程", "阅读"]}
save_path = Path("user_info.json")

# 写入json
with open(save_path, "w", encoding="utf-8") as f:
    json.dump(user_data, f, ensure_ascii=False, indent=2)

# 读取json到字典
with open(save_path, "r", encoding="utf-8") as f:
    load_data = json.load(f)

print(load_data["name"])
print(load_data["hobby"])
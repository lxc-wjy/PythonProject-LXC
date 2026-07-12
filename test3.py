# 指标结果 + 正常上限
index_data = [
    {"name": "血糖", "val": 22.9, "max": 5.9},
    {"name": "乳酸", "val": 17.0, "max": 1.7},
    {"name": "血钾", "val": 3.62, "max": 4.5},
    {"name": "二氧化碳分压", "val": 105.8, "max": 45}
]

abnormal_count = 0
print("===== 异常指标筛选结果 =====")
for item in index_data:
    if item["val"] > item["max"]:
        abnormal_count += 1
        print(f"异常：{item['name']}，检测值{item['val']}，上限{item['max']}")

print(f"\n本次共检测出 {abnormal_count} 项异常指标")
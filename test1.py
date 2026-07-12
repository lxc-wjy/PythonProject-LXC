# 检验指标字典
blood_test = {
    "pH值": {"result": 6.756, "ref_min": 7.35, "ref_max": 7.45},
    "氧分压": {"result": 83.8, "ref_min": 80, "ref_max": 100},
    "乳酸": {"result": 17.0, "ref_min": 1, "ref_max": 1.7}
}

# 1. 遍历打印全部指标
print("===== 检验指标列表 =====")
for name, info in blood_test.items():
    print(f"项目：{name}，检测值：{info['result']}，参考区间：{info['ref_min']}~{info['ref_max']}")

# 2. 异常容错读取
def get_test_item(item_name: str):
    try:
        data = blood_test[item_name]
        return f"查询成功：{item_name}，数值{data['result']}"
    except KeyError:
        return f"错误：不存在【{item_name}】这项检验指标"

# 测试正常项、不存在项
print("\n===== 查询测试 =====")
print(get_test_item("乳酸"))
print(get_test_item("钾离子"))
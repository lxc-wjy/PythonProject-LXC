def risk_level_judge():
    try:
        score = float(input("请输入检验风险分数："))
        if score < 30:
            level = "低风险"
        elif 30 <= score < 60:
            level = "中度风险"
        elif 60 <= score < 90:
            level = "高风险"
        else:
            level = "危重风险"
        print(f"风险等级：{level}")
    except ValueError:
        print("输入错误！请输入有效数字")

# 调用执行
risk_level_judge()
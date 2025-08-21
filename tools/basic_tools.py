# tools/basic_tools.py


def query_balance(current_cash, **kwargs):
    """查询当前余额"""
    print(f"[工具调用]: 查询余额。当前余额为: {current_cash}")
    # 注意：工具现在不改变世界，所以返回0代表现金变化量
    return 0, f"当前余额为: {current_cash}" 


def predict_cash_flow(economic_cycle, **kwargs):
    """根据经济周期预测现金流"""
    print(f"[工具调用]: 预测现金流。当前经济周期为: {economic_cycle}")
    if economic_cycle == "繁荣":
        prediction = "预测：现金流将大幅增加。"
    elif economic_cycle == "衰退":
        prediction = "预测：现金流可能减少。"
    else:
        prediction = "预测：现金流保持稳定。"
    # 同样，预测不改变世界，返回现金变化量为0
    return 0, prediction


def work_and_earn(economic_cycle, **kwargs):
    """工作赚钱，收入受经济周期影响"""
    print(f"[工具调用]: 工作赚钱。当前经济周期为: {economic_cycle}")
    if economic_cycle == "繁荣":
        earnings = 2000
        message = f"经济繁荣，你努力工作，赚取了 {earnings}！"
    elif economic_cycle == "衰退":
        earnings = 500
        message = f"经济衰退，工作机会减少，但你还是赚到了 {earnings}。"
    else:
        earnings = 1000
        message = f"经济平稳，你获得了常规收入 {earnings}。"
    # 关键：返回一个正数，代表现金的增加量
    return earnings, message

# 这是我们的“工具箱”
available_tools = {
    "查询余额": query_balance,
    "现金流预测": predict_cash_flow,
    "工作赚钱": work_and_earn,
}
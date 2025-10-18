# 展示定义加法---子函数
def add(num1str,num2str):


    # 将字符串转换为数字（浮点数），如果转换失败会抛出 ValueError
    # 注意：如果用户输入了多行文本，只有第一行会被 float() 处理成功，或者整个文本会被视为无效
    # 如果只需要第一行的数字，可能需要额外的处理，但这里先按整体文本尝试转换
    num1 = float(num1str.strip())
    num2 = float(num2str.strip())

    # 执行加法运算
    result = num1 + num2

    # 将结果转换为字符串
    result_str = str(result)

    # 将计算结果以字符串返回
    return (result_str)

    # -------------------------------------------------
# 展示定义减法---子函数
def reduce(num1str,num2str):


    # 将字符串转换为数字（浮点数），如果转换失败会抛出 ValueError
    # 注意：如果用户输入了多行文本，只有第一行会被 float() 处理成功，或者整个文本会被视为无效
    # 如果只需要第一行的数字，可能需要额外的处理，但这里先按整体文本尝试转换
    num1 = float(num1str.strip())
    num2 = float(num2str.strip())

    # 执行加法运算
    result = num1 - num2

    # 将结果转换为字符串
    result_str = str(result)

    # 将计算结果以字符串返回
    return (result_str)

    # -------------------------------------------------
# 展示定义乘法multiplication---子函数
def mult(num1str,num2str):


    # 将字符串转换为数字（浮点数），如果转换失败会抛出 ValueError
    # 注意：如果用户输入了多行文本，只有第一行会被 float() 处理成功，或者整个文本会被视为无效
    # 如果只需要第一行的数字，可能需要额外的处理，但这里先按整体文本尝试转换
    num1 = float(num1str.strip())
    num2 = float(num2str.strip())

    # 执行加法运算
    result = num1 * num2

    # 将结果转换为字符串
    result_str = str(result)

    # 将计算结果以字符串返回
    return (result_str)

    # -------------------------------------------------
# 展示定义除法division---子函数
def div(num1str,num2str):


    # 将字符串转换为数字（浮点数），如果转换失败会抛出 ValueError
    # 注意：如果用户输入了多行文本，只有第一行会被 float() 处理成功，或者整个文本会被视为无效
    # 如果只需要第一行的数字，可能需要额外的处理，但这里先按整体文本尝试转换
    num1 = float(num1str.strip())
    num2 = float(num2str.strip())

    # 执行加法运算
    result = num1 / num2

    # 将结果转换为字符串
    result_str = str(result)

    # 将计算结果以字符串返回
    return (result_str)

    # -------------------------------------------------
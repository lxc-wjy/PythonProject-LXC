# 自定义业务异常
class UserParamError(Exception):
    pass

def add_user(name):
    if len(name) < 2:
        raise UserParamError("用户名长度至少2位")

try:
    add_user("A")
except UserParamError as e:
    print("业务错误：", e)
""" 统一配置

:version: 0.3.261124
"""

class Settings:
    # 设置id_generator生成器的默认custom
    node_id: int = 0
    """ 节点标识（默认0，范围0-63） """
    # 设置validate_types装饰器的启用和禁用
    validate_types_enabled: bool = True
    """ 方法类型验证开关（默认True） """
    # 设置validate_types装饰器的判断程度（None为使用参数自己的值，其它值则代表外部设置）
    validate_types_strict: bool | None = None
    """ 方法类型严格验证开关（默认None） """
    # 设置LogPayload的默认日志模式（记录: 1, 发布: 2, 忽略: 64）
    log_mode: int = 1
    """ 日志模式（默认LogMode.RECORD） """
    # 设置BaseEnum中format_message函数的默认输出（采用message还是tip）
    use_enum_tip: bool = False
    """ 枚举按tip输出开关（默认False） """

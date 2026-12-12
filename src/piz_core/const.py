""" 常量

:version: 0.3.261204
"""
import re
from dataclasses import dataclass
from enum import Enum
from typing import Final

from piz_core.setting import Settings

NAMESPACE: Final[str] = "piz"
""" 命名空间 """
CORE_TAG: Final[str] = f"[{NAMESPACE}-core]"
""" 项目标签 """
UNKNOWN_TAG: Final[str] = "unknown"
""" 未知标签 """
_BASE_PATTERN = re.compile(r"^\[([A-Za-z]\d{3})](.*)$")
""" BaseEnum格式的正则表达式 """


@dataclass(frozen=True)
class ConfigConstant:
    """ 配置常量
    """
    PROFILES_ACTIVE: list[str] = (NAMESPACE, "profiles", "active")
    """ 配置piz.profiles.active """


class BaseEnum(Enum):
    """ 消息枚举基类
    """
    @property
    def code(self) -> str:
        """ 枚举值
        """
        return str(self.value[0])

    @property
    def message(self) -> str:
        """ 消息内容
        """
        return str(self.value[1])

    @property
    def tip(self) -> str:
        """ 提示
        """
        return str(self.value[2]) if len(self.value) > 2 else self.message

    def format_message(self, *args):
        detail = self.tip.format(*args) if Settings.use_enum_tip else self.message.format(*args)
        # message 里的 {} 需是合法占位符
        return f"[{self.code}]{detail}"

    @staticmethod
    def from_string(value: str) -> tuple[str, str]:
        """ 将字符串转换为code和message/tip的值
        """
        if match := _BASE_PATTERN.match(str(value)):
            return match.group(1), match.group(2)
        return "", value

    def __str__(self):
        from piz_core.util import dump_json

        return dump_json({"code": self.code, "message": self.message, "tip": self.tip})

    def __repr__(self):
        return f"[{self.code}]{self.message}"


class SysTag(BaseEnum):
    """ 系统标签枚举
    """
    SYSTEM = ("SYSTEM", "系统", "系统级基础设施、框架、公共服务、公共组件")
    BUSINESS = ("BUSINESS", "业务", "业务逻辑、业务规则、业务流程、业务数据")
    DATA = ("DATA", "数据", "结构化/非结构化数据、消息体、配置")
    CHART = ("CHART", "图表", "图表、统计表、报表")
    INPUT = ("INPUT", "输入", "接收的请求、参数、消息、外部数据流入")
    OUTPUT = ("OUTPUT", "输出", "发出的响应、结果、数据流出")
    STATE = ("STATE", "状态", "生命周期状态、状态快照、状态变更记录")
    ERROR = ("ERROR", "异常", "错误、故障、异常、不可恢复的失败")
    WARN = ("WARN", "警告", "警告、风险、降级、可容忍的异常")
    SECURITY = ("SECURITY", "安全", "认证、授权、加密、越权、攻击检测")
    AUDIT = ("AUDIT", "审计", "合规追踪、操作记录、变更审计")
    EVENT = ("EVENT", "事件", "一般事件、触发、调度、任务")
    PERF = ("PERF", "性能", "延迟、吞吐量、资源使用率、性能瓶颈")

    @classmethod
    def _missing_(cls, value: object):
        """ 使用 SysTag('DATA') 进行匹配否则返回 SysTag.ERROR
        """
        for tag in SysTag:
            # 尝试匹配code属性
            if str(value) == tag.code:
                return tag
        return cls.ERROR


class ErrorCode(BaseEnum):
    """ 异常消息枚举
    """
    # System（系统级、服务级、内部组件、运行时异常）
    S_000 = ("S000", "completion", "操作完成")
    S_200 = ("S200", "Internal runtime error", "内部运行错误")
    S_220 = ("S220", "Illegal state", "非法状态")
    S_221 = ("S221", "Task already started,\ttask: {0}", "任务（{0}）已经启动")
    S_222 = ("S222", "Task Not started", "任务尚未启动")
    S_230 = ("S230", "Type assertion failed", "类型断言失败")
    S_231 = ("S231", "Impl type mismatch,\texpected: {0},\tgot: {1}{2}", "期望类型（{0}）和实际类型（{1}）无法匹配")
    S_232 = ("S232", "Unsupported callable type,\tfunc: {0}", "不支持的类型（{0}）")
    S_240 = ("S240", "API unhandled exception,\tcause: {0}{1}", "API未处理的异常：{0}{1}")
    S_999 = ("S999", "System unknown error", "系统未知异常")

    # Parameter（请求参数、报文、接口契约、输入校验）
    P_000 = ("P000", "Parameter unknown error", "参数未知异常")
    P_100 = ("P100", "Required parameter missing", "必填参数缺失")
    P_101 = ("P101", "Argument not found in dict,\targs: {0}{1}", "参数字典中未找到字段（{0}）{1}")
    P_102 = ("P102", "Event types empty{1}", "事件类型为空")
    P_103 = ("P103", "Nested field access failed,\targs: {0}{1}", "无法使用路径（{0}）访问嵌套字段{1}")
    P_104 = ("P104", "Collection argument empty,\targs: {0}{1}", "字段（{0}）获取的集合为空值{1}")
    P_105 = ("P105", "Required constructor argument missing,\ttype: {0},\texpected: {1},\tgot: {2}{3}",
             "类（{0}）的构造函数中实际（{1}）和预期（{2}）的字段不匹配{3}")
    P_110 = ("P110", "Factory function invalid", "工厂函数无效")
    P_111 = ("P111", "instance function invalid,\tinstance name: {0}", "实例名称（{0}）的初始化无效")
    P_200 = ("P200", "Parameter format invalid", "参数格式错误")
    P_210 = ("P210", "Parameter annotation metadata invalid", "参数注解的元数据无效")
    P_211 = ("P211", "Missing Qualifier/Prop in Annotated metadata,\tfunc: {0},\targs: {1}",
             "方法（{0}）参数（{1}）对应Annotated注解缺少Qualifier定义")
    P_212 = ("P212", "Missing enum values,\ttype: {0}{1}", "类型（{0}）缺少对应的枚举值{1}")
    P_300 = ("P300", "Parameter mismatch", "参数无法匹配")
    P_310 = ("P310", "Type mismatch,\texpected: {0},\tgot: {1}{2}", "实际（{1}）和期望（{0}）的类型无法匹配{2}")
    P_311 = ("P311", "Unsupported type for row conversion,\ttype: {0}{1}", "类型（{0}）不支持原始数据的转换{1}")
    P_312 = ("P312", "Only Optional[type] is supported for union type{0}",
             "仅允许Optional[type]的联合类型方式{0}")
    P_313 = ("P313", "Unsupported type annotation,\tannotation: {0}{1}", "不支持的类型注解（{0}）{1}")
    P_320 = ("P320", "Value mismatch,\texpected: {0},\tgot: {1}{2}", "预期（{0}）和实际（{1}）的值不匹配{2}")
    P_321 = ("P321", "Unsupported enum value,\tvalue: {0},\ttype: {1}{2}", "枚举类型（{1}）不支持枚举值（{0}）{1}")
    P_330 = ("P330", "Parameter structure mismatch", "参数结构无法匹配")
    P_331 = ("P331", "Row length mismatch,\texpected: {0},\tgot: {1},\targs: {2}{3}",
             "参数（{2}）对应某行数据的预期（{0}）和实际（{1}）的字段个数不一致{3}")
    P_332 = ("P332", "Empty row data,\targs: {0}{1}", "参数（{0}）对应的原始数据为空值{1}")
    P_333 = ("P333", "Nested row data not allowed,\targs: {0}{1}", "无法解析参数（{0}）对应的嵌套型数据{1}")
    P_340 = ("P340", "Instance type inference failed", "实例类型推断失败")
    P_341 = ("P341", "Cannot infer instance type from arguments{0}", "无法通过参数（{0}）推断实例类型")
    P_400 = ("P400", "Parameter out of range", "参数超出范围")
    P_410 = ("P410", "Parameter value out of range", "参数的值超出范围")
    P_411 = ("P411", "Value below minimum,\tvalue: {0},\tmin: {1}{2}", "值（{0}）小于最小值（{1}）{2}")
    P_412 = ("P412", "Value not greater than minimum,\tvalue: {0},\tmin: {1}{2}", "值（{0}）必须大于最小值（{1}）{2}")
    P_421 = ("P421", "Value above maximum,\tvalue: {0},\tmax: {1}{2}", "值（{0}）大于最大值（{1}）{2}")
    P_422 = ("P422", "Value not less than maximum,\tvalue: {0},\tmax: {1}{2}", "值（{0}）必须小于最大值（{1}）{2}")
    P_430 = ("P430", "Bit width exceeded", "位宽超出限制")
    P_431 = ("P431", "Bit width overflow,\tfield: {0},\tlimit: {1}{2}", "字段（{0}）位宽溢出限制（{1}）{2}")
    P_440 = ("P440", "Parameter length exceeded", "参数长度超出限制")
    P_441 = ("P441", "Prompt length exceeds limit,\tlength: {0},\tlimit: {1}{2}", "当前提示词的长度（{0}）超出限制（{1}）{2}")

    # Business（业务逻辑、流程状态、业务规则冲突）
    B_000 = ("B000", "Business unknown error", "业务未知错误")
    B_300 = ("B300", "Business rule violated", "业务规则冲突")
    B_340 = ("B340", "Prompt content violation", "提示词已违规")
    B_341 = ("B341", "Prompt contains banned word,\tword: {0}{1}", "提示词包含禁用词（{0}）{1}")

    # Data（数据库、缓存、数据一致性、持久层）
    D_000 = ("D000", "Data unknown error", "数据未知错误")
    D_100 = ("D100", "Data not found", "数据无法找到")
    D_110 = ("D110", "No instance matched for type,\ttype: {0}", "类型（{0}）未匹配到任何实例")
    D_120 = ("D120", "Type matched multiple instances,\ttype: {0},\tnames: {1}", "通过类型（{0}）匹配到多实例（{1}）")
    D_130 = ("D130", "No instance resolved by type or name,\ttype: {0},\tname: {1}",
             "无法通过类型（{0}）或者名称（{1}）找到相关实例")
    D_140 = ("D140", "Named entry not found", "无法找到指定名称条目")
    D_141 = ("D141", "Skill not found,\tname: {0},\tavailable: {1}", "当前技能（{1}）中未找到技能（{0}）")
    D_800 = ("D800", "Data backup failed", "数据备份失败")
    D_810 = ("D811", "Database backup failed,\tpath: {0}", "路径（{0}）数据库备份失败")

    # Network/IO（网络通信、连接、超时、协议、文件IO）
    N_100 = ("N100", "Connection failed", "连接失败")
    N_110 = ("N110", "HTTP connection failed,\treason: {0},\turl: {1},\tmethod: {2}",
             "使用HTTP方法（{2}）连接（{1}）失败：{0}")

    # Config（配置缺失、格式错误、环境变量、配置中心）
    C_000 = ("C000", "Config unknown error", "配置未知错误")
    C_200 = ("C200", "Config format invalid", "配置格式错误")
    C_210 = ("C210", "Config structure invalid", "配置结构无效")
    C_211 = ("C211", "Config header mismatch,\texpected: {0},\tgot: {1}{2}",
             "配置区块头的期望格式（{0}）和实际格式（{1}）无法匹配{2}")
    C_212 = ("C212", "Config block not closed,\texpected: {0}{1}", "配置区块没有结束标识（{0}）{1}")
    C_300 = ("C300", "Config value illegal", "配置数据无效")
    C_310 = ("C310", "Config property read-only", "配置属性只读")
    C_311 = ("C311", "Attribute is read-only,\tattr: {0},\tclass: {1}", "属性（{0}）只读")
    C_320 = ("C320", "Config field invalid", "配置字段无效")
    C_321 = ("C321", "Invalid config field,\tallowed: {0}{1}", "配置的字段只允许（{0}）{1}")
    C_500 = ("C500", "Config file load failed", "配置文件加载失败")
    C_501 = ("C501", "Config file not found,\tpath: {0}", "配置文件（{0}）无法找到")


    @classmethod
    def _missing_(cls, value: object):
        """ 使用 ErrorCode('DATA') 进行匹配否则返回 ErrorCode.S_999
        """
        if _value := str(value):
            # 若格式不为X_NNN
            if not _value[:2].endswith("_"):
                _value = f"{_value[:1]}_{_value[1:]}"
            # 尝试匹配code属性
            for code in ErrorCode:
                if _value == code.code:
                    return code
        return cls.S_999

def namespaced(key: str) -> str:
    """ 自动处理重复前缀，确保拼接规范 """
    return f"{NAMESPACE}_{key.removeprefix(NAMESPACE + '_')}"
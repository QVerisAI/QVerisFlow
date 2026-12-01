"""
安全表达式评估测试

覆盖 safe_eval_condition / safe_eval_expression 的常见表达式。
Python 3.14 移除了 ast.Num、ast.Str 和 ast.NameConstant，
非字面量表达式不应再因此失败并返回默认值。
"""

import pytest

from src.utils.safe_eval import safe_eval_condition, safe_eval_expression

CONTEXT = {"score": 0.8, "status": "success", "result": {"ok": True, "items": [1, 2]}}


class TestSafeEvalCondition:
    """safe_eval_condition 测试"""

    @pytest.mark.parametrize(
        "expression, expected",
        [
            ("score >= 0.7", True),
            ("status == 'success'", True),
            ("score > 0.9 and status == 'success'", False),
            ("score > 0.9 or status == 'success'", True),
            ("not status == 'failed'", True),
            ("result['ok']", True),
            ("True", True),
            ("None", False),
        ],
    )
    def test_conditions(self, expression, expected):
        """测试比较、逻辑运算、字典访问和常量"""
        assert safe_eval_condition(expression, CONTEXT) is expected

    def test_unknown_variable_returns_default(self):
        """测试未知变量返回默认值"""
        assert safe_eval_condition("missing == 1", CONTEXT, default=True) is True


class TestSafeEvalExpression:
    """safe_eval_expression 测试"""

    @pytest.mark.parametrize(
        "expression, expected",
        [
            ("score", 0.8),
            ("status", "success"),
            ("result['items']", [1, 2]),
            ("'text'", "text"),
            ("42", 42),
        ],
    )
    def test_expressions(self, expression, expected):
        """测试变量、字典访问和字面量"""
        assert safe_eval_expression(expression, CONTEXT) == expected

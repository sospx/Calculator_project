import pytest
from calculator_file.tokenization import tokenization
from calculator_file.RPN import RPN
from calculator_file.calculation import calculation
from calculator_file.class_errors import *


# Тесты на корректные выражения
@pytest.mark.parametrize("expr,expected", [
    ("2 + 3 - 5", 0),
    ("10 - 4 - 6", 0),
    ("(2 + 3) * 4 - 20", 0),
    ("-5 + 10 - 5", 0),
    ("2 ** 3", 8),
    ("2 ** 3 ** 2", 512),
    ("(-2) ** 3", -8),
    ("-(2 ** 2) + 4", 0),
    ("3 * (2 + 1)", 9),
    ("(10 / 2) + (3 * 4) - 11", 6),
    ("4 * (3 + 2) / 10", 2.0),
    ("(5 - 3) * (2 + 4)", 12),
    ("2 ** (1 + 2)", 8),
    ("(2 + 3) ** 2", 25),
    ("10 / 5 / 2", 1.0),
    ("-(-5)", 5),
    ("-(-(-3))", -3),
    ("3 + 4 * 2 / (1 - 5) ** 2", 3.5),
    ("0 * (5 + 100)", 0),
    ("10 / 4", 2.5),
    ("(3.5 + 2.5) * 2", 12.0),
    ("(2.5 - 1.5) * 4", 4.0),
    ("2 ** 0", 1),
    ("0 ** 5", 0),
    ("5 ** 0", 1),
    ("(2 + 3) * ((4 - 2) ** 2)", 20),
])
def test_correct_expressions(expr, expected):
    tokens = tokenization(expr.replace(" ", ""))
    rpn = RPN(tokens)
    res = calculation(rpn)
    assert float(res) == expected


# Тесты на одно число
@pytest.mark.parametrize("expr,num", [
    ("42", 42),
    ("-7", -7),
    ("+123", 123),
    ("3.14", 3.14),
    ("0", 0),
    ("-0", 0),
    ("+0", 0),
    ("0.0", 0.0),
    ("-0.0", 0.0),
    ("+0.0", 0.0),
    ("1.0", 1.0),
    ("-1.5", -1.5),
    ("+2.5", 2.5),
    ("10.", 10.0),
    (".5", 0.5),
    ("-.5", -0.5),
    ("+.5", 0.5),
    ("999999999", 999999999),
    ("-999999999", -999999999),
])
def test_single_number(expr, num):
    tokens = tokenization(expr.replace(" ", ""))
    rpn = RPN(tokens)
    res = calculation(rpn)
    assert float(res) == num


# Тесты на два числа подряд
@pytest.mark.parametrize("expr", [
    "42 43",
    "10 5",
    "1 2 3",
    "5  6",
    "0 1",
    "-5 3",
    "3.14 2.71",
    ".5 1.5",
    "2+3 4",
    "1 2+3",
    "1. 2",
])
def test_invalid_sequence_two_numbers_in_a_row(expr):
    with pytest.raises(TwoNumbersInARowError):
        checking_two_numbers_in_a_row(expr)


# Тесты ошибки в скобках
@pytest.mark.parametrize("expr", [
    "1 + 2)",
    "(1 + 2",
    "(()",
    "())(",
    "((1 + 2)",
    "(1 + 2))",
    "((1 + 2) * 3",
    "(1 + (2 * 3)",
    "1 + (2 * 3))",
    "(((1 + 2) * 3)",
    "(1 + 2) * 3)",
    "((1 + 2)))",
    "((())) )",
    "(()())(",
    "()()",
    "(())()",
    "()",
    "((1 + 2)) )",
    "( (1 + 2)",
    "1 + (2 + 3)) + 4",
    "(1 + (2 + (3 + 4))",
    ")(1 + 2)",
    "(()())(()",
    "(((1))) )(",
    "(1 + 2))((3 + 4)",
])
def test_invalid_brackets(expr):
    with pytest.raises((InvalidSequenceError, ParenthesesError)):
        checking_empty_brackets(expr)


# Тесты на ошибку деления на ноль
@pytest.mark.parametrize("expr", [
    "1 / 0",
    "5 // 0",
    "(3 + 2) / 0",
    "10 / (5 - 5)",
    "10 // (2 * 0)",
    "(8 / 4) / 0",
    "100 / ((10 - 10))",
    "5 % 0",
    "(5 + 5) % (3 - 3)",
    "0 / 0",
    "0 // 0",
    "(0) / (0)",
    "-5 / 0",
    "5 / (-0)",
    "(-10) // 0",
    "(3 + 2) / (2 - 2)",
    "((1 + 2) * 3) / (4 - 4)",
    "(2 ** 3) / (8 - 8)",
    "4 / (2 * (1 - 1))",
    "10 / ((3 - 1) - 2)",
    "100 // (50 - 25 * 2)",
    "(3 + (2 / (1 - 1)))",
])
def test_division_by_zero(expr):
    tokens = tokenization(expr.replace(" ", ""))
    rpn = RPN(tokens)
    with pytest.raises(DivisionNumByZeroError):
        calculation(rpn)


# Тесты на ошибку остатка от деления на ноль
@pytest.mark.parametrize("expr", [
    "7 % 0",
    "10 % (5 - 5)",
    "(15 + 5) % (10 - 10)",
    "100 % (50 - 25 * 2)",
    "-7 % 0",
    "(-10) % (5 - 5)",
    "(3 + 2) % (2 - 2)",
    "(8 % 4) % 0",
    "0 % 0",
    "0 % (1 - 1)",
    "10 % ((2 + 3) - 5)",
    "(2 * 5) % (10 - 10)",
    "((7 + 3) * 2) % (20 - 20)",
])
def test_division_by_zero(expr):
    tokens = tokenization(expr.replace(" ", ""))
    rpn = RPN(tokens)
    with pytest.raises(InvalidSequenceError):
        calculation(rpn)


# Тесты на ошибки целочисленных операции только для целых
@pytest.mark.parametrize("expr", [
    "10.5 // 2",
    "7.2 % 3",
    "3.0 // 1",
    "5.5 % 2",
    "-4.2 // 2",
    "-7.5 % 3",
    "0.1 // 1",
    "0.0 % 1",
    "(3.5 + 2) // 2",
    "10 // (2.5)",
    "(7 % 2.0)",
    "(8.0 // 2) + 1",
])
def test_integer_only_operations(expr):
    tokens = tokenization(expr.replace(" ", ""))
    rpn = RPN(tokens)
    with pytest.raises(InvalidSequenceError):
        calculation(rpn)


# Тесты на смешанные типы: Int и Float
@pytest.mark.parametrize("expr,expected", [
    ("2 + 3.0", 5.0),
    ("4.5 - 2", 2.5),
    ("2 * 3.0", 6.0),
    ("5.0 / 2", 2.5),
])
def test_mixed_int_float(expr, expected):
    tokens = tokenization(expr.replace(" ", ""))
    rpn = RPN(tokens)
    res = calculation(rpn)
    assert float(res) == expected


# Тесты на вложенные скобки и приоритет операций
@pytest.mark.parametrize("expr,expected", [
    ("(2 + 3) * (4 + 5)", 45),
    ("((1 + 2) * (3 + 4)) ** 2", 441),
    ("(2 + 3) * 4 - 2 ** 3", 12),
])
def test_nested_brackets(expr, expected):
    tokens = tokenization(expr.replace(" ", ""))
    rpn = RPN(tokens)
    res = calculation(rpn)
    assert float(res) == expected


# Тесты на очень большие числа
@pytest.mark.parametrize("expr", [
    "10 ** 1000",
    "10 ** 10000",
    "2 ** 5000",
    "999999999999999999999999999999 * 999999999999999999999999999999",
    "10 ** 1000 + 10 ** 1000",
    "10 ** 500 * 10 ** 500",
    "(10 ** 100) ** 10",
    "123456789123456789123456789 ** 5",
    "2 ** 1000 * 2 ** 1000",

])
def test_large_numbers(expr):
    tokens = tokenization(expr.replace(" ", ""))
    rpn = RPN(tokens)
    try:
        res = calculation(rpn)
    except Exception as e:
        assert isinstance(e, CalculatorError)

import re


class CalculatorError(Exception):
    """Класс для всех ошибок калькулятора."""
    pass


class InvalidCharacterError(CalculatorError):
    """Недопустимый символ в выражении."""
    def __init__(self, char):
        super().__init__(f"Недопустимый символ: '{char}'!")


class InvalidSequenceError(CalculatorError):
    """Ошибочная последовательность символов."""
    def __init__(self, text):
        super().__init__(text)


class ParenthesesError(CalculatorError):
    """Ошибка со скобками."""
    def __init__(self, text):
        super().__init__(text)


class EmptyExpressionError(CalculatorError):
    """Пустое выражение."""
    def __init__(self):
        super().__init__("Пустое выражение недопустимо.")


class TwoNumbersInARowError(CalculatorError):
    """Отсутствие операторов между числами."""

    def __init__(self):
        super().__init__("Между двумя числами нет оператора!")


class DivisionNumByZeroError(CalculatorError):
    """Деление на ноль."""
    def __init__(self):
        super().__init__("Нельзя делить на ноль!!!")


def checking_two_numbers_in_a_row(expr: str):
    token_pattern = r'\d*\.\d+|\d+|[()+\-*/%]'
    tokens = re.findall(token_pattern, expr)

    last_was_number = False
    for token in tokens:
        try:
            float(token)
            is_number = True
        except ValueError:
            is_number = False

        if is_number:
            if last_was_number:
                raise TwoNumbersInARowError()
            last_was_number = True
        else:
            last_was_number = False


def checking_for_invalid_characters(expr: str):
    allowed_chars = set("0123456789+-*/%(). ")
    for ch in expr:
        if ch not in allowed_chars:
            raise InvalidCharacterError(ch)


def checking_empty_brackets(expr: str):
    if "()" in expr or ")(" in expr:
        raise ParenthesesError("Неверное расположение скобок!")
    if expr.count("(") != expr.count(")"):
        raise ParenthesesError("Несбалансированные скобки!")

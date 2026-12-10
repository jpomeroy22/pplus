

class Visitor:
    def visit_literal(self, expression):
        raise NotImplementedError

    def visit_grouping(self, expression):
        raise NotImplementedError

    def visit_unary(self, expression):
        raise NotImplementedError

    def visit_binary(self, expression):
        raise NotImplementedError

    def visit_variable(self, expression):
        raise NotImplementedError

    def visit_assign(self, expression):
        raise NotImplementedError

    def visit_logic(self, expression):
        raise NotImplementedError

    def visit_call(self, expression):
        raise NotImplementedError


class Expression:
    def accept(self, visitor):
        raise NotImplementedError


class Literal(Expression):
    def __init__(self, value):
        self.value = value

    def accept(self, visitor):
        return visitor.visit_literal(self)


class Grouping(Expression):
    def __init__(self, expression):
        self.expression = expression

    def accept(self, visitor):
        return visitor.visit_grouping(self)


class Unary(Expression):
    def __init__(self, operator, right):
        self.operator = operator
        self.right = right

    def accept(self, visitor):
        return visitor.visit_unary(self)


class Binary(Expression):
    def __init__(self, left, operator, right):
        self.left = left
        self.operator = operator
        self.right = right

    def accept(self, visitor):
        return visitor.visit_binary(self)


class Variable(Expression):
    def __init__(self, name):
        self.name = name

    def accept(self, visitor):
        return visitor.visit_variable(self)


class Assign(Expression):
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def accept(self, visitor):
        return visitor.visit_assign(self)


class Logic(Expression):
    def __init__(self, left, operator, right):
        self.left = left
        self.operator = operator
        self.right = right

    def accept(self, visitor):
        return visitor.visit_logic(self)


class Call(Expression):
    def __init__(self, callee, paren, arguments):
        self.callee = callee
        self.paren = paren
        self.arguments = arguments

    def accept(self, visitor):
        return visitor.visit_call(self)
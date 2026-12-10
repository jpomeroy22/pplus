

class StatementVisitor:
    def visit_expression_statement(self, statement):
        raise NotImplementedError

    def visit_print_statement(self, statement):
        raise NotImplementedError

    def visit_let_statement(self, statement):
        raise NotImplementedError

    def visit_block_statement(self, statement):
        raise NotImplementedError

    def visit_if_statement(self, statement):
        raise NotImplementedError

    def visit_while_statement(self, statement):
        raise NotImplementedError

    def visit_function_statement(self, statement):
        raise NotImplementedError

    def visit_return_statement(self, statement):
        raise NotImplementedError
    

class Statement:
    def accept(self, visitor):
        raise NotImplementedError
    

class ExpressionStatement(Statement):
    def __init__(self, expression):
        self.expression = expression

    def accept(self, visitor):
        return visitor.visit_expression_statement(self)


class PrintStatement(Statement):
    def __init__(self, expression):
        self.expression = expression

    def accept(self, visitor):
        return visitor.visit_print_statement(self)


class LetStatement(Statement):
    def __init__(self, name, initializer):
        self.name = name
        self.initializer = initializer

    def accept(self, visitor):
        return visitor.visit_let_statement(self)


class BlockStatement(Statement):
    def __init__(self, statements):
        self.statements = statements

    def accept(self, visitor):
        return visitor.visit_block_statement(self)


class IfStatement(Statement):
    def __init__(self, condition, then_branch, else_branch):
        self.condition = condition
        self.then_branch = then_branch
        self.else_branch = else_branch

    def accept(self, visitor):
        return visitor.visit_if_statement(self)


class WhileStatement(Statement):
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

    def accept(self, visitor):
        return visitor.visit_while_statement(self)


class FunctionStatement(Statement):
    def __init__(self, name, params, body):
        self.name = name
        self.params = params
        self.body = body

    def accept(self, visitor):
        return visitor.visit_function_statement(self)


class ReturnStatement(Statement):
    def __init__(self, keyword, value):
        self.keyword = keyword
        self.value = value

    def accept(self, visitor):
        return visitor.visit_return_statement(self)
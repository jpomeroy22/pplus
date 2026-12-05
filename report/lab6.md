# Lab 6: Control Flow - pplus

## Grammar
```
statement   → exprStmt | printStmt | block | ifStmt | whileStmt | forStmt ;
ifStmt      → "if" "(" expression ")" statement ( "else" statement )? ;
whileStmt   → "while" "(" expression ")" statement ;
forStmt     → "for" "(" ( letDecl | exprStmt | ";" ) expression? ";" expression? ")" statement ;

assignment  → IDENTIFIER "=" assignment | logic_or ;
logic_or    → logic_and ( "or" logic_and )* ;
logic_and   → equality ( "and" equality )* ;
```
Rest of the grammar is the same as Lab 5.

## Changes from Lox
From Lab 1:
- fun into def, nil into none, var into let
- Added % modulo
- Comments use # instead of //
- Only ASCII letters/digits, anything else is unexpected character

From Lab 2:
- Literals print as true/false/none instead of Python's True/False/None
- Numbers always print as floats
- AST uses the visitor pattern so we can reuse the same classes later

From Lab 3:
- `%` is in factor
- `none` is a primary literal instead of `nil`

From Lab 4:
- `true`/`false` turn into `1`/`0` in math, and `0` is false, anything else is true
- `print` shows strings without quotes, so `print "one";` shows `one`

From Lab 5:
- Variables use `let` instead of `var`

From Lab 6:
- `none` is false in `if`, `while`, `and`, `or`

## If and While
- `if (a == 1) print "yes";` runs if the condition is true
- `else` is optional and runs if the condition is false
- `while (a < 4) { ... }` keeps running while the condition is true
- `false`, `0`, and `none` are false, everything else is true

## Let in an If
- `if (true) let a = 1;` is an error
- The body of an `if` has to be a statement, and `let` isn't a statement
- Using braces works: `if (true) { let a = 1; print a; }`
- Same as Lox

## Dangling Else
- In `if (true) if (false) print "a"; else print "b";` the `else` could go with either `if`
- The `else` goes with the closest `if`
- Same as Lox

## For Loops
- Desugaring means turning something into code the language already knows how to run
- The parser turns a `for` loop into a `while` loop inside a block
- `for (let a = 1; a < 4; a = a + 1) print a;` becomes:
```
{
  let a = 1;
  while (a < 4) {
    print a;
    a = a + 1;
  }
}
```
- All 3 parts are optional, no condition means it loops forever

Parsing code:
```python
def for_statement(self):
    self.consume(TokenType.LEFT_PAREN, "Expect '(' after 'for'.")

    if self.match(TokenType.SEMICOLON):
        initializer = None
    elif self.match(TokenType.LET):
        initializer = self.let_declaration()
    else:
        initializer = self.expression_statement()

    if self.check(TokenType.SEMICOLON):
        condition = None
    else:
        condition = self.expression()
    self.consume(TokenType.SEMICOLON, "Expect ';' after loop condition.")

    if self.check(TokenType.RIGHT_PAREN):
        increment = None
    else:
        increment = self.expression()
    self.consume(TokenType.RIGHT_PAREN, "Expect ')' after for clauses.")

    body = self.statement()

    if increment is not None:
        body = BlockStatement([body, ExpressionStatement(increment)])

    if condition is None:
        condition = Literal(True)
    body = WhileStatement(condition, body)

    if initializer is not None:
        body = BlockStatement([initializer, body])

    return body
```
- Reads the initializer, condition, increment, and body
- Puts the body and increment in a block
- Wraps that in a `while`
- Puts the initializer and the `while` in another block

## Logical Operators
- `and` and `or`
- `false and ...` and `true or ...` skip the right side
- They return the value, so `1 or 2` gives `1`

## Errors
- Format: `[line N] Error: message`
- Missing `(` after if: `Expect '(' after 'if'.`
- Missing `)` after if: `Expect ')' after if condition.`
- Missing `(` after while: `Expect '(' after 'while'.`
- Missing `)` after while: `Expect ')' after condition.`
- Missing `(` after for: `Expect '(' after 'for'.`
- Missing `)` after for: `Expect ')' after for clauses.`
- `let` in an if without braces: `Expect expression.`

## How to Run
- Python3, no extra packages. Run from repo root.
- REPL: `python src/pplus.py`
- File: `python src/pplus.py test/lab6/for.pp`
- Tests: `python test/lab6/run_tests.py` -- output saved to test/lab6/output

## Tests

### Test 1, if and else
Input:
```
let a = 1;
if (a == 1) print "yes";
if (a == 2) print "yes"; else print "no";
if (a < 2) {
  print "small";
} else {
  print "big";
}
```
Expected: `yes`, `no`, `small`

Actual:
```
yes
no
small
```

### Test 2, while
Input:
```
let a = 1;
while (a < 4) {
  print a;
  a = a + 1;
}
```
Expected: `1` to `3`

Actual:
```
1
2
3
```

### Test 3, for
Input:
```
for (let a = 1; a < 4; a = a + 1) print a;
let b = 0;
for (b = 1; b < 3; b = b + 1) print b;
```
Expected: `1` to `3`, then `1` to `2`

Actual:
```
1
2
3
1
2
```

![for output](for_output.png)

### Test 4, and / or
Input:
```
print true and false or true;
print 1 or 2;
print none or "test";
print false and "test";
```
Expected: `true`, `1`, `test`, `false`

Actual:
```
true
1
test
false
```

### Test 5, dangling else
Input:
```
if (true) if (false) print "a"; else print "b";
```
Expected: `b`

Actual:
```
b
```

### Test 6, let in an if without braces
Input:
```
if (true) let a = 1;
```
Expected: error

Actual:
```
[line 1] Error: Expect expression.
```

### Test 7, let in an if with braces
Input:
```
if (true) { let a = 1; print a; }
```
Expected: `1`

Actual:
```
1
```

### Test 8, missing ( after if
Input:
```
if a == 1) print 1;
```
Expected: error

Actual:
```
[line 1] Error: Expect '(' after 'if'.
```

### Test 9, missing ) after if
Input:
```
if (true print 1;
```
Expected: error

Actual:
```
[line 1] Error: Expect ')' after if condition.
```

### Test 10, missing ( after while
Input:
```
while true) print 1;
```
Expected: error

Actual:
```
[line 1] Error: Expect '(' after 'while'.
```

### Test 11, missing ) after while
Input:
```
while (false print 1;
```
Expected: error

Actual:
```
[line 1] Error: Expect ')' after condition.
```

### Test 12, missing ( after for
Input:
```
for let a = 1; a < 4; a = a + 1) print a;
```
Expected: error

Actual:
```
[line 1] Error: Expect '(' after 'for'.
[line 1] Error: Expect ';' after expression.
```
- The second error is from panic mode skipping ahead and hitting the extra `)`

### Test 13, missing ) after for
Input:
```
for (let a = 1; a < 4; a = a + 1 print a;
```
Expected: error

Actual:
```
[line 1] Error: Expect ')' after for clauses.
```

### Test 14, REPL
Input:
```
let a = 1;
while (a < 3) { print a; a = a + 1; }
for (let b = 1; b < 3; b = b + 1) print b;
```
Expected: `1 2`, then `1 2`

Actual:
```
> > 1
2
> 1
2
>
```

All tests pass.

## Known limitations
- In the REPL, a loop or block has to be on one line
- Errors give the line number but not which token caused it
- No failing tests
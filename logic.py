class CalculatorLogic:
    def __init__(self):
        # store the current expression
        self.expression = ""
    
    def process_input(self, value: str) -> str:
        # handle the button resses and returns the updated value
        if value == "C":
            return self.clear()
        elif value == "⌫":
            return self.backspace()
        elif value == "=":
            return self.evaluate()
        else:
            # append the value to the expression
            self.expression += value
            return self.expression
    
    def clear(self) -> str:
        # clears the current expression
        self.expression = ""
        return self.expression
    
    def backspace(self) -> str:
        # removes the last character from the expression
        self.expression = self.expression[:-1]
        return self.expression
    
    def evaluate(self) -> str:
        # evaluates the current expression and returns the result
        try:
            # replace the custom symbols with python operators
            expr = self.expression.replace("×", "*").replace("÷", "/")
            result = eval(expr)
            
            # remove the trailing .0 for integer results
            if isinstance(result, float) and result.is_integer():
                result = int(result)
                
            self.expression = str(result)
            return self.expression
        
        except ZeroDivisionError:
            self.expression= ""
            return "Error: Division by zero"
        except Exception:
            self.expression = ""
            return "Error"
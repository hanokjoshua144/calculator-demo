# calculator.py
def add(a, b):
return a + b
def subtract(a, b):
return a - b
def multiply(a, b):
return a * b
def divide(a, b):
if b == 0:
raise ValueError(&quot;Cannot divide by zero&quot;)
return a / b
if __name__ == &quot;__main__&quot;:
print(&quot;5 + 3 =&quot;, add(5, 3))
print(&quot;5 - 3 =&quot;, subtract(5, 3))
print(&quot;5 * 3 =&quot;, multiply(5, 3))
print(&quot;5 / 3 =&quot;, divide(5, 3))
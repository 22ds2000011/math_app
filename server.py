from flask import Flask, request, render_template
from Maths import summation, substraction, multiplication

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate')
def calculate():
    num1 = float(request.args.get('num1'))
    num2 = float(request.args.get('num2'))
    operation = request.args.get('operation')
    
    if operation == 'sum':
        result = summation(num1, num2)
    elif operation == 'subtract':
        result = substraction(num1, num2)
    elif operation == 'multiply':
        result = multiplication(num1, num2)
    else:
        return "Invalid Operation", 400
    if result.is_integer():
        result = int(result)
    return str(result)




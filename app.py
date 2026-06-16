from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        
        # Get numbers and operator from request data
        num1_str = data.get('num1')
        num2_str = data.get('num2')
        operator = data.get('operator')
        
        # Check if fields are empty
        if num1_str is None or num2_str is None or operator is None:
            return jsonify({'error': 'Please fill in all fields.'}), 400
            
        # Convert inputs to float
        num1 = float(num1_str)
        num2 = float(num2_str)
        
        # Perform calculations based on the operator
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                return jsonify({'error': 'Cannot divide by zero.'}), 400
            result = num1 / num2
        else:
            return jsonify({'error': 'Invalid operator selected.'}), 400
            
        # If result is a whole number (e.g. 5.0), display it as an integer (e.g. 5)
        if result.is_integer():
            result = int(result)
            
        return jsonify({'result': result})
        
    except ValueError:
        return jsonify({'error': 'Invalid input. Please enter valid numbers.'}), 400
    except Exception as e:
        return jsonify({'error': f'An unexpected error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)

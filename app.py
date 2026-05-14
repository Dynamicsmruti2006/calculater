from flask import Flask
from flask_cors import CORS
from backend.routes import api_bp
from flask import render_template

def create_app():
    app = Flask(__name__)
    CORS(app) # Enable CORS for frontend-backend communication
    
    # Register API routes
    app.register_blueprint(api_bp, url_prefix='/api')

    # Serve Frontend
    @app.route('/')
    def index():
        return render_template('index.html')

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)

    class CalculationEngine:
    @staticmethod
    def arithmetic(op: str, num1: float, num2: float) -> float:
        if op == 'add':
            return num1 + num2
        elif op == 'sub':
            return num1 - num2
        elif op == 'mul':
            return num1 * num2
        elif op == 'div':
            if num2 == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            return num1 / num2
        else:
            raise ValueError(f"Unsupported operation: {op}")

    @staticmethod
    def convert(conversion_type: str, value: str) -> str:
        value = value.strip()
        try:
            if conversion_type == 'dec_to_bin':
                return bin(int(value))[2:]
            
            elif conversion_type == 'bin_to_dec':
                return str(int(value, 2))
            
            elif conversion_type == 'bin_to_oct':
                dec = int(value, 2)
                return oct(dec)[2:]
            
            elif conversion_type == 'oct_to_dec':
                return str(int(value, 8))
            
            elif conversion_type == 'bin_to_hex':
                dec = int(value, 2)
                return hex(dec)[2:].upper()
            
            elif conversion_type == 'hex_to_dec':
                return str(int(value, 16))
            
            elif conversion_type == 'oct_to_hex':
                dec = int(value, 8)
                return hex(dec)[2:].upper()
            else:
                raise ValueError(f"Unsupported conversion: {conversion_type}")
        except ValueError:
            raise ValueError("Invalid input for the selected conversion base.")

from flask import Blueprint, request, jsonify
from backend.engine import CalculationEngine

api_bp = Blueprint('api', __name__)
engine = CalculationEngine()

@api_bp.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        op = data.get('operator')
        num1 = float(data.get('num1'))
        num2 = float(data.get('num2'))
        
        result = engine.arithmetic(op, num1, num2)
        return jsonify({"success": True, "result": result}), 200
        
    except ZeroDivisionError as e:
        return jsonify({"success": False, "error": str(e)}), 400
    except (ValueError, TypeError):
        return jsonify({"success": False, "error": "Invalid numerical input."}), 400
    except Exception as e:
        return jsonify({"success": False, "error": "Internal Server Error."}), 500

@api_bp.route('/convert', methods=['POST'])
def convert():
    try:
        data = request.get_json()
        conv_type = data.get('conversion_type')
        value = data.get('value')
        
        result = engine.convert(conv_type, value)
        return jsonify({"success": True, "result": result}), 200
        
    except ValueError as e:
        return jsonify({"success": False, "error": str(e)}), 400
    except Exception as e:
        return jsonify({"success": False, "error": "Internal Server Error."}), 500            
from flask import Flask, render_template, request, jsonify
import json
import random
from chatbot import EcoChatbot

app = Flask(__name__)

# Initialize chatbot
chatbot = EcoChatbot()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    response = chatbot.get_response(user_message)
    return jsonify({'response': response})

@app.route('/products', methods=['GET'])
def get_products():
    category = request.args.get('category')
    with open('data/products.json', 'r') as f:
        products_data = json.load(f)
    
    products = products_data['products']
    if category:
        products = [p for p in products if p['category'] == category]
    
    return jsonify({'products': products})

@app.route('/product/<int:product_id>')
def get_product(product_id):
    with open('data/products.json', 'r') as f:
        products_data = json.load(f)
    
    product = next((p for p in products_data['products'] if p['id'] == product_id), None)
    if product:
        return jsonify({'product': product})
    return jsonify({'error': 'Product not found'}), 404

if __name__ == '__main__':
    import os
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    port = int(os.getenv('PORT', 5000))
    app.run(debug=debug_mode, port=port, host='0.0.0.0')

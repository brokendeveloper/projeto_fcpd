from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def get_orders():
    return jsonify([
        {"id": 101, "item": "Book", "amount": 25.50},
        {"id": 102, "item": "Pen", "amount": 2.00}
    ])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)

from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}}) 

foods = []

@app.route('/')
def hello():
    return "Welcome to Food list"

@app.route('/Foods', methods=['POST'])
def create_foodId():
    data = request.get_json()
    new_food = {
        'id': data['id'],
        'food': data['food'],
        'type': data['type']
    }
    foods.append(new_food)
    return jsonify(new_food), 201


@app.route('/Foods/read', methods=['GET'])
def getFood():
    return jsonify(foods)


@app.route('/Foods/<int:id>', methods=['PUT'])
def Update_Food(id):
    data = request.get_json()
    for item in foods:
        if item['id'] == id:
            item['food'] = data['food']
            item['type'] = data['type']
            return jsonify(item)
    return jsonify({'error':'food not found'}),404

@app.route('/Foods/<int:id>',methods=['DELETE'])
def DeleteFood(id):
    data = request.get_json()
    for index, item in enumerate(foods):
        if item['id'] == id:
            deleted_item = foods.pop(index)
            return jsonify({'message':'food Deleted Successfully','deleted_item':deleted_item}),200
    return jsonify({'error':'item Not Found'}), 404


if __name__ == '__main__':
    app.run(debug=True)

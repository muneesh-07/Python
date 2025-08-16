from flask import Flask,jsonify,request
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}}) 


app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Shiro07@localhost/food_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Food(db.Model):
    id = db.Column(db.Integer,primary_key=True)

    food = db.Column(db.String(100),nullable=False)

    type = db.Column(db.String(50),nullable=False)

    def to_dict(self):
        return {
            "id":self.id,
            "food":self.food,
            "type":self.type
        }
    

@app.route('/Foods', methods=['POST'])
def create_food():
    data = request.get_json()

    new_food = Food(
        food = data['food'],
        type = data['type']
    ) 
    db.session.add(new_food)
    db.session.commit()
    return jsonify(new_food.to_dict()), 201

@app.route('/Foods',methods=['GET'])
def get_food():
    foods = Food.query.all()
    food_list = [food.to_dict() for food in foods]
    return jsonify(food_list)

@app.route('/Foods/<int:id>',methods=["PUT"])
def update_food(id):
    food_up = Food.query.get(id)

    if food_up is None:
        return jsonify({'Error':'Food Not Found'}),404

    data = request.get_json()
    food_up.food = data['food']
    food_up.type = data['type']
    db.session.commit()
    return jsonify(food_up.to_dict())

@app.route('/Foods/<int:id>',methods=['DELETE'])
def delete_food(id):
    food_del = Food.query.get(id)
    
    if food_del is None:
        return jsonify({'Error':'Food Not Found!'}),404
    
    db.session.delete(food_del)
    db.session.commit()
    return jsonify({'message':'Food Deleted Successfully!'}),200


if __name__ == '__main__':
    app.run(debug=True)
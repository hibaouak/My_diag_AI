from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
from flask_bcrypt import Bcrypt
from flask_cors import CORS  # <-- Ajouté pour autoriser le frontend React

app = Flask(__name__)
CORS(app)  # Autorise toutes les requêtes depuis n'importe quel frontend
bcrypt = Bcrypt(app)

# ⚙️ Configuration MySQL
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''       # Si tu as un mot de passe, mets-le ici
app.config['MYSQL_DB'] = 'diagnostic_medical'

mysql = MySQL(app)

# Route pour l'inscription
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    full_name = data.get('full_name')
    email = data.get('email')
    password = data.get('password')

    if not full_name or not email or not password:
        return jsonify({'message': 'Tous les champs sont obligatoires'}), 400

    # 🔐 Hash du mot de passe
    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

    cursor = mysql.connection.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (full_name, email, password) VALUES (%s, %s, %s)",
            (full_name, email, hashed_password)
        )
        mysql.connection.commit()
    except:
        return jsonify({'message': 'Email déjà utilisé'}), 409
    finally:
        cursor.close()

    return jsonify({'message': 'Inscription réussie'}), 201

if __name__ == '__main__':
    app.run(debug=True)

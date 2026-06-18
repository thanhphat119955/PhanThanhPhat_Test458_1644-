from flask import Flask, request, jsonify
from playfair.playfair_cipher import PlayfairCipher

app = Flask(__name__)
playfair_cipher = PlayfairCipher()

@app.route('/api/playfair/encrypt', methods=['POST'])
def encrypt():
    data = request.get_json()
    plaintext = data.get('plaintext', '')
    key = data.get('key', '')
    
    ciphertext = playfair_cipher.encrypt(plaintext, key)
    return jsonify({"ciphertext": ciphertext})

@app.route('/api/playfair/decrypt', methods=['POST'])
def decrypt():
    data = request.get_json()
    ciphertext = data.get('ciphertext', '')
    key = data.get('key', '')
    
    plaintext = playfair_cipher.decrypt(ciphertext, key)
    return jsonify({"plaintext": plaintext})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
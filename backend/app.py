from flask import Flask, request, jsonify
from flask_cors import CORS
from models.post import Post
import time
import mysql.connector

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False
CORS(app)

# Aguardar banco de dados estar pronto
def wait_for_db():
    max_retries = 30
    for i in range(max_retries):
        try:
            conn = Post.get_connection()
            conn.close()
            print("Database connected successfully!")
            return
        except mysql.connector.Error:
            print(f"Waiting for database... ({i+1}/{max_retries})")
            time.sleep(2)
    raise Exception("Could not connect to database")

wait_for_db()

@app.after_request
def after_request(response):
    response.headers['Content-Type'] = 'application/json; charset=utf-8'
    return response

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'}), 200

@app.route('/api/posts', methods=['GET'])
def get_posts():
    try:
        posts = Post.get_all()
        return jsonify(posts), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts/<int:post_id>', methods=['GET'])
def get_post(post_id):
    try:
        post = Post.get_by_id(post_id)
        if post:
            return jsonify(post), 200
        return jsonify({'error': 'Post not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts', methods=['POST'])
def create_post():
    try:
        data = request.get_json()
        if not data or not data.get('title') or not data.get('content') or not data.get('author'):
            return jsonify({'error': 'Missing required fields'}), 400
        
        post_id = Post.create(data['title'], data['content'], data['author'])
        return jsonify({'id': post_id, 'message': 'Post created successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts/<int:post_id>', methods=['PUT'])
def update_post(post_id):
    try:
        data = request.get_json()
        if not data or not data.get('title') or not data.get('content') or not data.get('author'):
            return jsonify({'error': 'Missing required fields'}), 400
        
        success = Post.update(post_id, data['title'], data['content'], data['author'])
        if success:
            return jsonify({'message': 'Post updated successfully'}), 200
        return jsonify({'error': 'Post not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    try:
        success = Post.delete(post_id)
        if success:
            return jsonify({'message': 'Post deleted successfully'}), 200
        return jsonify({'error': 'Post not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

import mysql.connector
import os

class Post:
    @staticmethod
    def get_connection():
        return mysql.connector.connect(
            host=os.getenv('DB_HOST', 'database'),
            user=os.getenv('DB_USER', 'bloguser'),
            password=os.getenv('DB_PASSWORD', 'blogpass'),
            database=os.getenv('DB_NAME', 'blogdb'),
            charset='utf8mb4',
            collation='utf8mb4_unicode_ci',
            use_unicode=True
        )

    @staticmethod
    def get_all():
        conn = Post.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM posts ORDER BY created_at DESC")
        posts = cursor.fetchall()
        cursor.close()
        conn.close()
        return posts

    @staticmethod
    def get_by_id(post_id):
        conn = Post.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM posts WHERE id = %s", (post_id,))
        post = cursor.fetchone()
        cursor.close()
        conn.close()
        return post

    @staticmethod
    def create(title, content, author):
        conn = Post.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO posts (title, content, author) VALUES (%s, %s, %s)",
            (title, content, author)
        )
        conn.commit()
        post_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return post_id

    @staticmethod
    def update(post_id, title, content, author):
        conn = Post.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE posts SET title = %s, content = %s, author = %s WHERE id = %s",
            (title, content, author, post_id)
        )
        conn.commit()
        affected = cursor.rowcount
        cursor.close()
        conn.close()
        return affected > 0

    @staticmethod
    def delete(post_id):
        conn = Post.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM posts WHERE id = %s", (post_id,))
        conn.commit()
        affected = cursor.rowcount
        cursor.close()
        conn.close()
        return affected > 0

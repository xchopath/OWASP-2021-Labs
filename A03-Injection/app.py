from flask import Flask, request, render_template, redirect, session, render_template_string, send_file, abort
import pymysql
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'supersecretkey'
app.config['SESSION_COOKIE_HTTPONLY'] = False

def wait_for_mysql(host, user, password, database, port=3306):
    while True:
        try:
            conn = pymysql.connect(
                host=host,
                user=user,
                password=password,
                database=database,
                port=port
            )
            conn.close()
            print("MySQL Ready!")
            break
        except pymysql.MySQLError as e:
            print(f"Waiting for MySQL ({e})")
            time.sleep(2)

wait_for_mysql("db", "root", "root", "blogdb")

def get_db():
    return pymysql.connect(
        host="db",
        user="root",
        password="root",
        database="blogdb",
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route('/')
def index():
    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("SELECT * FROM posts ORDER BY date DESC")
        posts = cursor.fetchall()
    return render_template('index.html', posts=posts)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        db = get_db()
        with db.cursor() as cursor:
            query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
            cursor.execute(query)
            user = cursor.fetchone()
            if user:
                session['username'] = user['username']
                return redirect('/')
            else:
                return "Invalid credentials"
    return render_template('login.html')

from flask import render_template_string

@app.route('/posts')
def view_post():
    post_id = request.args.get('post', '')
    db = get_db()
    with db.cursor() as cursor:
        cursor.execute(f"SELECT * FROM posts WHERE id = '{post_id}'")
        post = cursor.fetchone()
    if not post:
        return "Post not found", 404

    rendered_title = render_template_string(post['title'])
    rendered_content = render_template_string(post['content'])

    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>{{ title }}</title>
        <style>
            body { font-family: sans-serif; max-width: 800px; margin: 50px auto; padding: 20px; }
            .post { border: 1px solid #ccc; padding: 20px; border-radius: 8px; }
            a { text-decoration: none; color: blue; }
            .back { margin-top: 20px; display: block; }
        </style>
    </head>
    <body>
        <div class="post">
            <h1>{{ rendered_title | safe }}</h1>
            <div>{{ rendered_content | safe }}</div>
        </div>
        <a class="back" href="/">← Back to Home</a>
    </body>
    </html>
    """

    return render_template_string(html_template, title=post['title'], rendered_title=rendered_title, rendered_content=rendered_content)


@app.route('/posts/add', methods=['GET', 'POST'])
def add_post():
    if 'username' not in session:
        return redirect('/login')
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        author = session.get('username', 'guest')
        date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        db = get_db()
        with db.cursor() as cursor:
            cursor.execute("INSERT INTO posts (title, content, author, date) VALUES (%s, %s, %s, %s)", (title, content, author, date))
            db.commit()
        return redirect('/')
    return render_template('add_post.html')

@app.route('/posts/edit')
def edit_post_form():
    if 'username' not in session:
        return redirect('/login')

    post_id = request.args.get('post', '')
    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("SELECT * FROM posts WHERE id = %s", (post_id,))
        post = cursor.fetchone()

    if not post:
        return "Post not found", 404

    return render_template('edit_post.html', post=post)

@app.route('/posts/edit', methods=['POST'])
def edit_post_submit():
    if 'username' not in session:
        return redirect('/login')

    post_id = request.args.get('post', '')
    title = request.form['title']
    content = request.form['content']

    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("SELECT * FROM posts WHERE id = %s", (post_id,))
        post = cursor.fetchone()

        if not post:
            return "Post not found", 404

        cursor.execute("UPDATE posts SET title = %s, content = %s WHERE id = %s", (title, content, post_id))
        db.commit()

    return redirect(f'/posts?post={post_id}')

@app.route('/posts/delete')
def delete_post():
    if 'username' not in session:
        return redirect('/login')

    post_id = request.args.get('post', '')

    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("SELECT * FROM posts WHERE id = %s", (post_id,))
        post = cursor.fetchone()

        if not post:
            return "Post not found", 404

        cursor.execute("DELETE FROM posts WHERE id = %s", (post_id,))
        db.commit()

    return redirect('/')

@app.route('/search')
def search():
    query = request.args.get('query', '')

    db = get_db()
    with db.cursor() as cursor:
        sql = "SELECT * FROM posts WHERE title LIKE %s OR content LIKE %s"
        wildcard_query = f"%{query}%"
        cursor.execute(sql, (wildcard_query, wildcard_query))
        results = cursor.fetchall()

    # intentionally unescaped for XSS demo
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
      <title>Search Results</title>
      <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>
    <body class="container mt-5">
      <h2 class="mb-4">🔍 Results for: {query}</h2>
    """

    if not results:
        html += "<div class='alert alert-warning'>No matching posts found.</div>"
    else:
        for post in results:
            html += f"""
            <div class="card mb-4 shadow-sm border-0">
              <div class="card-body">
                <h4 class="card-title">{post['title']}</h4>
                <p class="card-text text-muted small">
                  by <strong>{post['author']}</strong> on {post['date']}
                </p>
                <p class="card-text">{post['content'][:200]}...</p>
                <div class="text-end">
                  <a href="/posts?post={post['id']}" class="btn btn-sm btn-primary">Read More →</a>
                </div>
              </div>
            </div>
            """

    html += """
      <a href="/" class="btn btn-secondary mt-4">← Back to Home</a>
    </body>
    </html>
    """

    return html

@app.route('/image')
def get_image():
    filename = request.args.get('file')

    if not filename:
        return "File parameter is missing", 400
    file_path = os.path.join('images/', filename)

    if os.path.exists(file_path) and os.path.isfile(file_path):
        return send_file(file_path)
    else:
        return abort(404)

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

# بەستنەوە بە داتابەیسەکەوە
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",          # پاسوۆردەکە بەتاڵ بکەرەوە (هیچی تێدا مەنووسە)
        database="kurd_cinema" # دڵنیابەوە کە داتابەیسەکەت بەم ناوە دروست کردووە
    )

@app.route('/')
def home():
    # وەرگرتنی ئەو دەقەی کە بەکارهێنەر لە سندوقی گەڕاندا نووسیویەتی
    search_query = request.args.get('search', '')
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    if search_query:
        # ئەگەر گەڕان هەبوو، تەنها ئەو فیلمە بهێنە کە ناوەکەی هاوشێوەی دەقەکەیە
        query = "SELECT * FROM movies WHERE title LIKE %s ORDER BY created_at DESC"
        cursor.execute(query, ('%' + search_query + '%',))
    else:
        # ئەگەر گەڕان نەبوو، هەموو فیلمەکان وەک خۆیان بهێنە
        cursor.execute("SELECT * FROM movies ORDER BY created_at DESC LIMIT 8")
        
    movies_list = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('index.html', movies=movies_list, search_query=search_query)

@app.route('/movie/<int:movie_id>')
def watch_movie(movie_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # هێنانی زانیاری ئەو فیلمە دیاریکراوەی کە کلیکی لێکراوە
    cursor.execute("SELECT * FROM movies WHERE id = %s", (movie_id,))
    movie = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    # ئەگەر فیلمەکە بوونی هەبوو، بینێره بۆ لاپەڕەی سەیرکردن
    if movie:
        return render_template('player.html', movie=movie)
    return "فیلمەکە نەدۆزرایەوە!", 404

from flask import request, redirect, url_for

# ١. لاپەڕەی پانێڵی بەڕێوەبردن
@app.route('/admin')
def admin_panel():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # هێنانی هەموو فیلمەکان بۆ ئەوەی لە پانێڵەکەشدا بیانبینیت
    cursor.execute("SELECT id, title, release_year FROM movies ORDER BY created_at DESC")
    all_movies = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('admin.html', movies=all_movies)

# ٢. وەرگرتنی زانیاری فۆرمەکە و پاشەکەوتکردنی لە داتابەیس
@app.route('/admin/add', methods=['POST'])
def add_movie():
    # وەرگرتنی داتاكان لە فۆرمی HTML کەوە
    title = request.form['title']
    description = request.form['description']
    release_year = request.form['release_year']
    genre = request.form['genre']
    category = request.form['category']
    poster_url = request.form['poster_url']
    video_url = request.form['video_url']
    
    # داخڵکردنی داتاکان بۆ ناو داتابەیس
    conn = get_db_connection()
    cursor = conn.cursor()
    sql = """INSERT INTO movies (title, description, release_year, genre, category, poster_url, video_url) 
             VALUES (%s, %s, %s, %s, %s, %s, %s)"""
    values = (title, description, release_year, genre, category, poster_url, video_url)
    
    cursor.execute(sql, values)
    conn.commit() # پاشەکەوتکردنی گۆڕانکارییەکان
    
    cursor.close()
    conn.close()
    
    # گەڕانەوە بۆ لاپەڕەی پانێڵ دوای تەواوبوون
    return redirect(url_for('admin_panel'))

if __name__ == '__main__':
    app.run(debug=True)
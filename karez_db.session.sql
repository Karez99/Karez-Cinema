-- ١. دروستکردنی داتابەیسەکە
CREATE DATABASE kurd_cinema;

-- ٢. چوونە ناو داتابەیسەکە
USE kurd_cinema;

-- ٣. دروستکردنی خشتەی فیلمەکان
CREATE TABLE movies (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    release_year INT,
    genre VARCHAR(100),
    category VARCHAR(50),
    poster_url VARCHAR(555),
    video_url VARCHAR(555) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ٤. زیادکردنی یەک فیلمی نموونەیی بۆ ئەوەی لاپەڕەکە بەتاڵ نەبێت
INSERT INTO movies (title, description, release_year, genre, category, poster_url, video_url)
VALUES (
    'Gladiator II', 
    'چیرۆکی فیلمی گلادیاتۆر ٢', 
    2024, 
    'Action', 
    'ژێرنووس', 
    'https://images.unsplash.com/photo-1626814026160-2237a95fc5a0?q=80&w=400', 
    'https://www.w3schools.com/html/mov_bbb.mp4'
);
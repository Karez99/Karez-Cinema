const featuredMovies = [
    {
        title: "Gladiator II",
        desc: "دوای چەندین ساڵ، لوکیۆس ناچار دەبێت بچێتە ناو کۆلۆسیۆم دوای ئەوەی ماڵەکەی لەلایەن ئیمپراتۆرە ستەمکارەکانی ڕۆماوە داگیر دەکرێت...",
        image: "https://images.unsplash.com/photo-1536440136628-849c177e76a1?q=80&w=1200"
    },
    {
        title: "Interstellar",
        desc: "کۆمەڵێک گەردوونناس لە ڕێگەی کونی کرمەوە گەشت دەکەن بۆ دۆزینەوەی هەسارەیەکی نوێ بۆ مرۆڤایەتی دوای ئەوەی زەوی بەرەو لەناوچوون دەچێت...",
        image: "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?q=80&w=1200"
    }
];

let currentIndex = 0;

function changeHeroMovie() {
    const heroSection = document.getElementById('hero-slider');
    const heroTitle = document.getElementById('slider-title');
    const heroDesc = document.getElementById('slider-desc');
    
    if (heroSection && heroTitle && heroDesc) {
        const movie = featuredMovies[currentIndex];
        heroSection.style.backgroundImage = `linear-gradient(to top, #0f0f0f, transparent), url('${movie.image}')`;
        heroTitle.textContent = movie.title;
        heroDesc.textContent = movie.desc;
        
        currentIndex = (currentIndex + 1) % featuredMovies.length;
    }
}

// یەکەمجار ڕاستەوخۆ کار بکات
changeHeroMovie();
// پاشان هەر ٥ چرکە جارێک بگۆڕێت
setInterval(changeHeroMovie, 5000);
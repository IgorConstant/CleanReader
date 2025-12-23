// Carregar dados do artigo
document.addEventListener('DOMContentLoaded', () => {
    const articleData = sessionStorage.getItem('articleData');

    if (!articleData) {
        window.location.href = '/';
        return;
    }

    const article = JSON.parse(articleData);

    // Preencher conteúdo
    document.getElementById('articleTitle').textContent = article.title;
    document.getElementById('articleAuthor').textContent = article.authors.join(', ');
    document.getElementById('articleDate').textContent = article.date;
    document.getElementById('articleSource').textContent = article.domain;
    document.getElementById('articleSource').href = article.url;

    // Imagem (se disponível)
    if (article.image) {
        const imgContainer = document.getElementById('articleImageContainer');
        const img = document.getElementById('articleImage');
        img.src = article.image;
        img.alt = article.title;
        imgContainer.style.display = 'block';
    }

    // Texto
    const textContainer = document.getElementById('articleText');
    article.text.forEach(paragraph => {
        const p = document.createElement('p');
        p.textContent = paragraph;
        textContainer.appendChild(p);
    });
});

// Controle de tamanho da fonte
let fontSize = 18;
const articleContainer = document.getElementById('articleContainer');

document.getElementById('increaseFontBtn').addEventListener('click', () => {
    if (fontSize < 24) {
        fontSize += 2;
        articleContainer.style.fontSize = fontSize + 'px';
        localStorage.setItem('fontSize', fontSize);
    }
});

document.getElementById('decreaseFontBtn').addEventListener('click', () => {
    if (fontSize > 14) {
        fontSize -= 2;
        articleContainer.style.fontSize = fontSize + 'px';
        localStorage.setItem('fontSize', fontSize);
    }
});

// Carregar tamanho salvo
const savedFontSize = localStorage.getItem('fontSize');
if (savedFontSize) {
    fontSize = parseInt(savedFontSize);
    articleContainer.style.fontSize = fontSize + 'px';
}

// Tema - Modo Claro/Escuro
const themeToggle = document.getElementById('themeToggle');
const htmlElement = document.documentElement;

// Carregar tema salvo ao iniciar
const savedTheme = localStorage.getItem('theme') || 'light';
if (savedTheme === 'dark') {
    document.body.setAttribute('dark', '');
    updateThemeIcon();
}

// Alternar tema
themeToggle.addEventListener('click', () => {
    const isDarkMode = document.body.hasAttribute('dark');
    
    if (isDarkMode) {
        document.body.removeAttribute('dark');
        localStorage.setItem('theme', 'light');
    } else {
        document.body.setAttribute('dark', '');
        localStorage.setItem('theme', 'dark');
    }
    
    updateThemeIcon();
});

// Atualizar ícone e texto do botão
function updateThemeIcon() {
    const isDarkMode = document.body.hasAttribute('dark');
    const icon = themeToggle.querySelector('.theme-icon');
    const text = themeToggle.querySelector('.theme-text');
    
    if (isDarkMode) {
        icon.textContent = '☀️';
        text.textContent = 'Modo Claro';
    } else {
        icon.textContent = '🌙';
        text.textContent = 'Modo Escuro';
    }
}

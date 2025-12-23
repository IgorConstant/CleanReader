// Gerenciamento do modal
const modal = document.getElementById('urlModal');
const openModalBtn = document.getElementById('openModalBtn');
const closeModalBtn = document.getElementById('closeModalBtn');
const cancelBtn = document.getElementById('cancelBtn');
const modalOverlay = document.getElementById('modalOverlay');
const extractForm = document.getElementById('extractForm');
const urlInput = document.getElementById('urlInput');
const errorMessage = document.getElementById('errorMessage');
const extractBtn = document.getElementById('extractBtn');

// Abrir modal
openModalBtn.addEventListener('click', () => {
    modal.classList.add('active');
    setTimeout(() => urlInput.focus(), 100);
});

// Fechar modal
[closeModalBtn, cancelBtn, modalOverlay].forEach(el => {
    el.addEventListener('click', closeModal);
});

function closeModal() {
    modal.classList.remove('active');
    extractForm.reset();
    errorMessage.textContent = '';
    errorMessage.style.display = 'none';
}

// Submeter formulário
extractForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const url = urlInput.value.trim();
    if (!url) return;

    // Mostrar loading
    extractBtn.disabled = true;
    extractBtn.querySelector('.btn-text').style.display = 'none';
    extractBtn.querySelector('.btn-loader').style.display = 'inline';
    errorMessage.style.display = 'none';

    try {
        const response = await fetch('/extract', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ url })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Erro ao extrair conteúdo');
        }

        // Salvar dados e redirecionar
        sessionStorage.setItem('articleData', JSON.stringify(data));
        window.location.href = '/article';

    } catch (error) {
        errorMessage.textContent = error.message;
        errorMessage.style.display = 'block';
        extractBtn.disabled = false;
        extractBtn.querySelector('.btn-text').style.display = 'inline';
        extractBtn.querySelector('.btn-loader').style.display = 'none';
    }
});

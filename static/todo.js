const toggleBtn = document.getElementById('toggleMode');
toggleBtn.addEventListener('click', () => {
    document.body.classList.toggle('dark');
    toggleBtn.textContent = document.body.classList.contains('dark') ? '☀️ Light' : '🌙 Night';
    localStorage.setItem('mode', document.body.classList.contains('dark') ? 'dark' : 'light');
});
window.addEventListener('load', () => {
    const savedMode = localStorage.getItem('mode');
    if (savedMode === 'dark') {
        document.body.classList.add('dark');
        toggleBtn.textContent = '☀️ Light';
    } else {
        toggleBtn.textContent = '🌙 Night';
    }
});

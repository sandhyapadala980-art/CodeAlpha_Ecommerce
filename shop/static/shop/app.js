document.addEventListener('change', (event) => {
    const input = event.target.closest('[data-auto-submit]');
    if (input) {
        input.closest('form')?.requestSubmit();
    }
});
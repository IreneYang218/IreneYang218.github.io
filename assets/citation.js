document.addEventListener('click', async (event) => {
  const button = event.target.closest('[data-copy-target]');
  if (!button) return;

  const target = document.getElementById(button.dataset.copyTarget);
  const status = button.closest('.citation-content')?.querySelector('.copy-status');
  if (!target) return;

  try {
    await navigator.clipboard.writeText(target.textContent.trim());
    button.textContent = 'Copied';
    if (status) status.textContent = 'Citation copied to clipboard.';
    window.setTimeout(() => {
      button.textContent = 'Copy';
      if (status) status.textContent = '';
    }, 1800);
  } catch (error) {
    if (status) status.textContent = 'Copy failed. Select the citation text manually.';
  }
});

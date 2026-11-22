(() => {
  const archive = document.currentScript.dataset.archive;
  const legacySections = new Set(['#skills', '#ml', '#nlp', '#ds']);

  function openArchivedSection() {
    if (legacySections.has(location.hash)) {
      location.replace(archive + location.hash);
    }
  }

  openArchivedSection();
  window.addEventListener('hashchange', openArchivedSection);
})();

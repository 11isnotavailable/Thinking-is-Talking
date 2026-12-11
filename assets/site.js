const dialog = document.querySelector('.lightbox');
const zoomImage = dialog.querySelector('img');
const zoomRange = dialog.querySelector('input');
const closeButton = dialog.querySelector('.close-lightbox');
let previousFocus;

document.querySelectorAll('[data-zoom]').forEach(button => {
  button.addEventListener('click', () => {
    previousFocus = button;
    dialog.querySelector('h2').textContent = button.dataset.title;
    zoomImage.src = button.dataset.zoom;
    zoomImage.alt = button.dataset.title;
    dialog.querySelector('.lightbox-pdf').href = button.dataset.pdf;
    zoomRange.value = '100';
    zoomImage.style.width = '100%';
    dialog.showModal();
    closeButton.focus();
  });
});
closeButton.addEventListener('click', () => dialog.close());
dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
dialog.addEventListener('close', () => previousFocus?.focus());
zoomRange.addEventListener('input', () => { zoomImage.style.width = `${zoomRange.value}%`; });

const tabs = [...document.querySelectorAll('[data-matrix]')];
function selectMatrix(tab) {
  tabs.forEach(item => {
    item.setAttribute('aria-selected', String(item === tab));
    item.tabIndex = item === tab ? 0 : -1;
  });
  const panel = document.querySelector('#matrix-panel');
  panel.setAttribute('aria-labelledby', tab.id);
  const title = `Communication compatibility · ${tab.dataset.title}`;
  const stem = `assets/figures/${tab.dataset.matrix}`;
  const button = panel.querySelector('[data-zoom]');
  Object.assign(button.dataset, {zoom: `${stem}.svg`, pdf: `${stem}.pdf`, title});
  button.setAttribute('aria-label', `Expand: ${title}`);
  const image = panel.querySelector('img');
  image.src = `${stem}.svg`;
  image.alt = title;
  panel.querySelector('figcaption span').textContent = title;
  panel.querySelector('figcaption a').href = `${stem}.pdf`;
}
tabs.forEach((tab, index) => {
  tab.addEventListener('click', () => selectMatrix(tab));
  tab.addEventListener('keydown', event => {
    let next;
    if (event.key === 'ArrowRight') next = tabs[(index + 1) % tabs.length];
    if (event.key === 'ArrowLeft') next = tabs[(index + tabs.length - 1) % tabs.length];
    if (event.key === 'Home') next = tabs[0];
    if (event.key === 'End') next = tabs[tabs.length - 1];
    if (next) {event.preventDefault(); selectMatrix(next); next.focus();}
  });
});

document.querySelector('.copy-button').addEventListener('click', async () => {
  const code = document.querySelector('.citation-box code');
  const status = document.querySelector('.copy-status');
  try {
    await navigator.clipboard.writeText(code.textContent);
    status.textContent = 'BibTeX copied.';
  } catch {
    const selection = window.getSelection();
    const range = document.createRange();
    range.selectNodeContents(code);
    selection.removeAllRanges();
    selection.addRange(range);
    status.textContent = 'Citation selected. Use your browser’s Copy command.';
  }
});

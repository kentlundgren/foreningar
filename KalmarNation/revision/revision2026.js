// Gemensamt skript för revision2026.html och revision2026_eng.html.
// UPPDATERING 2026-12-17: ny fil. Teknikrutan och direktlänkar till rubriker.

// 1. Teknikrutan: öppnas med knappen nere till höger, stängs med ×, klick utanför eller Esc.
const overlay = document.getElementById('techModal');
const openBtn = document.getElementById('techBtn');
const closeBtn = document.getElementById('techClose');
const setModal = (show) => {
  overlay.classList.toggle('show', show);
  (show ? closeBtn : openBtn).focus();
};
openBtn.addEventListener('click', () => setModal(true));
closeBtn.addEventListener('click', () => setModal(false));
overlay.addEventListener('click', (e) => { if (e.target === overlay) setModal(false); });
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && overlay.classList.contains('show')) setModal(false);
});

// 2. Direktlänkar: ett "#" efter varje rubrik med id kopierar adressen till avsnittet.
//    Länken stoppar klicket så att en hopfälld anteckning inte öppnas eller stängs av misstag.
document.querySelectorAll('h2[id], h3[id]').forEach((heading) => {
  const link = document.createElement('a');
  link.className = 'anchor-link';
  link.href = '#' + heading.id;
  link.textContent = '#';
  link.setAttribute('aria-label', heading.textContent.trim() + ' – #');
  link.addEventListener('click', (e) => {
    e.stopPropagation();
    if (navigator.clipboard) navigator.clipboard.writeText(link.href);
  });
  heading.append(' ', link);
});

// 3. Kommer man via en länk till ett avsnitt i en hopfälld anteckning fälls den ut.
const openTarget = () => {
  const target = location.hash && document.getElementById(location.hash.slice(1));
  const box = target && target.closest('details');
  if (box) box.open = true;
};
window.addEventListener('hashchange', openTarget);
openTarget();

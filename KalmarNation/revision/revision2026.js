// Gemensamt skript för revision2026.html och revision2026_eng.html.
// UPPDATERING 2026-12-17: ny fil; länk även till granskningsstegen. Teknikrutan och direktlänkar till rubriker.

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

// 2. Direktlänkar: varje rubrik och granskningssteg har ett "#". Ett klick på rubriken eller
//    på "#" sätter adressen i adressfältet, kopierar den och bekräftar det kort.
const toast = document.createElement('div');
toast.className = 'anchor-toast';
toast.setAttribute('role', 'status');
document.body.append(toast);
let timer;
const share = (id) => {
  history.replaceState(null, '', '#' + id);
  const word = document.documentElement.lang === 'en' ? 'Direct link copied' : 'Direktlänk kopierad';
  const show = (text) => {
    toast.textContent = text;
    toast.classList.add('show');
    clearTimeout(timer);
    timer = setTimeout(() => toast.classList.remove('show'), 2500);
  };
  // Går det inte att kopiera står adressen ändå i adressfältet
  if (navigator.clipboard) navigator.clipboard.writeText(location.href).then(() => show(word), () => show('#' + id));
  else show('#' + id);
};
document.querySelectorAll('h2[id], h3[id], tr.row-group-header[id]').forEach((target) => {
  const host = target.tagName === 'TR' ? target.querySelector('td') : target;
  const link = document.createElement('a');
  link.className = 'anchor-link';
  link.href = '#' + target.id;
  link.textContent = '#';
  link.setAttribute('aria-label', host.textContent.trim() + ' – #');
  host.append(' ', link);
  host.classList.add('has-anchor');
  host.addEventListener('click', (e) => {
    // Vanliga länkar inne i rubriken ska fungera som vanligt
    const clicked = e.target.closest('a');
    if (clicked && clicked !== link) return;
    e.preventDefault(); // en hopfälld anteckning ska inte öppnas eller stängas av klicket
    share(target.id);
  });
});

// 3. Kommer man via en länk till ett avsnitt i en hopfälld anteckning fälls den ut.
const openTarget = () => {
  const target = location.hash && document.getElementById(location.hash.slice(1));
  const box = target && target.closest('details');
  if (box) box.open = true;
};
window.addEventListener('hashchange', openTarget);
openTarget();

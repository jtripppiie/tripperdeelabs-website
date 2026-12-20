/* Local-only directory filtering. Product links work without JavaScript. */
(() => {
  'use strict';
  const controls = document.querySelector('.directory-controls');
  if (!controls) return;
  const rows = [...document.querySelectorAll('.studio-apps > li')];
  const search = document.querySelector('#app-search');
  const buttons = [...controls.querySelectorAll('[data-category]')];
  const count = document.querySelector('#directory-count');
  const more = document.querySelector('#show-all-apps');
  const empty = document.querySelector('#directory-empty');
  let category = 'all', expanded = false;
  const normalize = value => value.toLocaleLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '');
  function render() {
    const words = normalize(search.value.trim()).split(/\s+/).filter(Boolean);
    const matches = rows.filter(row => (category === 'all' || row.dataset.category === category) && words.every(word => normalize(row.dataset.search).includes(word)));
    const limited = category === 'all' && !words.length && !expanded;
    const visible = limited ? matches.slice(0, 12) : matches;
    const shown = new Set(visible);
    rows.forEach(row => { row.hidden = !shown.has(row); });
    buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.category === category)));
    count.textContent = visible.length === matches.length ? `${matches.length} ${matches.length === 1 ? 'app' : 'apps'}` : `${visible.length} of ${matches.length} apps`;
    empty.hidden = matches.length > 0;
    more.hidden = visible.length === matches.length;
    more.textContent = `Show all ${matches.length} apps ↓`;
  }
  buttons.forEach(button => button.addEventListener('click', () => {category = button.dataset.category; expanded = false; render();}));
  search.addEventListener('input', render);
  more.addEventListener('click', () => {
    const firstNew = rows.find(row => row.hidden);
    expanded = true; render();
    if (firstNew) firstNew.querySelector('a').focus({preventScroll:true});
  });
  document.querySelector('#reset-directory').addEventListener('click', () => {category='all'; search.value=''; expanded=false; render(); search.focus();});
  // Preserve inbound links to category anchors from the older homepage.
  function readHash() {
    const legacy = {'#phone-apps':'apps','#phone-games':'games','#watch-faces':'watches','#watch-data':'watches','#in-development':'all'};
    if (Object.hasOwn(legacy, location.hash)) {
      category = legacy[location.hash]; expanded=true; render();
      document.querySelector('#apps').scrollIntoView({behavior:'instant'});
    }
  }
  controls.hidden = false; render(); readHash();
  window.addEventListener('hashchange', readHash);
})();

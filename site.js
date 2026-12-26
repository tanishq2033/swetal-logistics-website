const get = selector => document.querySelector(selector);
const menu = get('#menu');
const header = get('header');
const nav = header.querySelector('nav');

function setMenuOpen(open) {
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
  header.classList.toggle('menu-open', open);
  if (!open) nav.querySelectorAll('details[open]').forEach(item => { item.open = false; });
}

menu.onclick = () => setMenuOpen(!nav.classList.contains('open'));
document.addEventListener('click', event => {
  if (nav.classList.contains('open') &&
      !menu.contains(event.target) &&
      (!nav.contains(event.target) || event.target.closest('a[href]'))) {
    setMenuOpen(false);
  }
  document.querySelectorAll('details[open]').forEach(item => {
    if (!item.contains(event.target)) item.open = false;
  });
});
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  const wasOpen = nav.classList.contains('open');
  setMenuOpen(false);
  if (wasOpen) menu.focus();
});
function chooseExploreTopics() {
  document.querySelectorAll('[data-random-topics]').forEach(grid => {
    const topics = [...grid.children];
    const candidates = [...topics];
    const selected = new Set();
    const count = Math.min(3, candidates.length);
    for (let i = 0; i < count; i++) {
      const index = i + Math.floor(Math.random() * (candidates.length - i));
      [candidates[i], candidates[index]] = [candidates[index], candidates[i]];
      selected.add(candidates[i]);
    }
    topics.forEach(topic => { topic.hidden = !selected.has(topic); });
  });
}
chooseExploreTopics();
addEventListener('pageshow', event => {
  document.body.classList.remove('page-leave');
  document.documentElement.classList.remove('navigating');
  if (event.persisted) chooseExploreTopics();
});
// Smooth cross-page navigation transitions (respects reduced motion & new-tab clicks)
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
if (!reduceMotion && !CSS.supports('view-transition-name', 'root')) {
  document.addEventListener('click', e => {
    const link = e.target.closest('a[href]');
    if (!link || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if (link.target && link.target !== '_self') return;
    if (link.hasAttribute('download')) return;
    const raw = link.getAttribute('href') || '';
    if (raw.startsWith('#') || /^(mailto:|tel:|javascript:)/i.test(raw)) return;
    const url = new URL(link.href, location.href);
    if (url.origin !== location.origin) return;
    if (url.pathname === location.pathname && url.search === location.search && url.hash) return;
    e.preventDefault();
    document.documentElement.classList.add('navigating');
    document.body.classList.add('page-leave');
    setTimeout(() => { location.href = url.href; }, 170);
  });
} else if (!reduceMotion) {
  document.addEventListener('click', e => {
    const link = e.target.closest('a[href]');
    if (!link || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if (link.target && link.target !== '_self') return;
    const raw = link.getAttribute('href') || '';
    if (raw.startsWith('#') || /^(mailto:|tel:|javascript:)/i.test(raw)) return;
    const url = new URL(link.href, location.href);
    if (url.origin === location.origin && !(url.pathname === location.pathname && url.search === location.search && url.hash)) {
      document.documentElement.classList.add('navigating');
    }
  });
}
const brandIntro = get('.brand-intro');
if (brandIntro) {
  if (scrollY >= 40 || matchMedia('(prefers-reduced-motion: reduce)').matches) {
    brandIntro.remove();
  } else {
    brandIntro.addEventListener('animationend', e => {
      if (e.animationName === 'intro-lift') brandIntro.remove();
    });
  }
}
const homeHero = get('.hero.home');
// Reveal homepage content once as it enters view, without a scroll listener.
if (homeHero && 'IntersectionObserver' in window && 'animate' in Element.prototype) {
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const entrance = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entrance.unobserve(entry.target);
      if (motion.matches) continue;
      entry.target.animate([
        { opacity: 0.72, transform: 'translateY(12px)' },
        { opacity: 1, transform: 'translateY(0)' }
      ], { duration: 380, easing: 'cubic-bezier(.22,1,.36,1)' });
    }
  }, { threshold: 0.12 });
  document.querySelectorAll(
    '.facts > div, .founder > div, main .sec-head, #services .card-body'
  ).forEach(element => entrance.observe(element));
}

if (homeHero) {
  if (scrollY < 40 && !reduceMotion) homeHero.classList.add('intro-anim');
  const slides = [...homeHero.querySelectorAll('.bg')];
  const links = [
    ['/transportation', 'Road transportation'],
    ['/warehouse', 'Warehousing'],
    ['/private-railway', 'Private railway siding']
  ];
  const count = get('#count');
  const feature = get('#feature');
  const pause = get('#pause');
  const arrowIco = '<svg class="ico" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="square" aria-hidden="true"><path d="M4 12L12 4M5.5 4H12V10.5"/></svg>';
  let current = 0;
  let timer = null;
  let userPaused = reduceMotion;

  function move(step) {
    current = (current + step + slides.length) % slides.length;
    slides.forEach((img, i) => img.classList.toggle('active', i === current));
    if (count) count.textContent = '0' + (current + 1) + ' / 0' + slides.length;
    if (feature) {
      const basePath = document.body.dataset.basePath || '';
      feature.href = basePath + links[current][0];
      feature.innerHTML = links[current][1] + ' ' + arrowIco;
    }
  }
  function setAuto(run) {
    clearInterval(timer);
    timer = null;
    if (run && !document.hidden) timer = setInterval(() => move(1), 7500);
    if (pause) {
      pause.textContent = run ? 'Ⅱ' : '▶';
      pause.setAttribute('aria-label', run ? 'Pause slideshow' : 'Play slideshow');
    }
  }
  if (pause) pause.onclick = () => { userPaused = !userPaused; setAuto(!userPaused); };
  homeHero.querySelectorAll('.rail button:not(#pause)').forEach((button, i) => {
    button.onclick = () => { userPaused = true; setAuto(false); move(i ? 1 : -1); };
  });
  document.addEventListener('visibilitychange', () => setAuto(!userPaused && !document.hidden));
  setAuto(!userPaused);
}
const player = get('#player');
document.querySelectorAll('[data-film]').forEach(button => {
  button.onclick = () => {
    const film = button.dataset.film;
    const video = document.createElement('video');
    const basePath = document.body.dataset.basePath || '';
    const mediaBase = document.body.dataset.mediaBase || `${basePath}/assets`;
    video.src = `${mediaBase}/${film}.mp4`;
    video.title = 'Swetal Logistics film';
    video.allow = 'autoplay; fullscreen';
    video.controls = video.autoplay = video.playsInline = true;
    get('#player div').replaceChildren(video);
    player.showModal();
  };
});
player.onclose = () => get('#player div').replaceChildren();
document.querySelectorAll('.close').forEach(button => button.onclick = () => button.closest('dialog').close());
const chat = get('#chat');
function updateScrollChrome() {
  header.classList.toggle('scrolled', scrollY > 40);
  const pastHero = homeHero ? scrollY > 350 : true;
  chat.classList.toggle('show', pastHero);
}
addEventListener('scroll', updateScrollChrome, {passive:true});
addEventListener('pageshow', updateScrollChrome, {passive:true});
updateScrollChrome();
requestAnimationFrame(() => document.body.classList.add('ui-ready'));
chat.onclick = () => get('#guide').showModal();
get('#quick').onsubmit = event => {
  event.preventDefault();
  const fields = event.target.elements;
  location.href = 'https://wa.me/919822202660?text=' + encodeURIComponent('Hello Swetal Logistics, I am interested in ' + fields.service.value + '. ' + fields.note.value);
};
const contact = get('#contact');
if (contact) contact.onsubmit = async event => {
  event.preventDefault();
  const send = get('#contact button');
  const status = get('output');
  send.disabled = true;
  status.textContent = 'Sending…';
  try {
    const response = await fetch(contact.action, {method:'POST', body:new FormData(contact),signal:AbortSignal.timeout(20000)});
    if (!response.ok) throw Error();
    const body = await response.text();
    if (/error|failed|<html|"success":false/i.test(body)) throw Error();
    contact.reset();
    status.textContent = 'Thank you. Your enquiry was submitted.';
  } catch {
    status.textContent = 'Delivery could not be confirmed. Please call +91 98222 02660 or email swetal.logistics@gmail.com.';
  } finally {send.disabled = false;}
};

if (contact) get('#email').onclick = () => {
  if (!contact.reportValidity()) return;
  const body = Array.from(new FormData(contact), ([name,value]) => name + ': ' + value).join('\n');
  location.href = 'mailto:swetal.logistics@gmail.com?subject=Logistics%20enquiry&body=' + encodeURIComponent(body);
};

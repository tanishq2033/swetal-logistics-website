const get = selector => document.querySelector(selector);
const menu = get('#menu');
const header = get('header');
menu.onclick = () => {
  const open = get('nav').classList.toggle('open');
  menu.setAttribute('aria-expanded', open);
  header.classList.toggle('menu-open', open);
};
document.addEventListener('click', event => {
  document.querySelectorAll('details').forEach(item => {
    if (!item.contains(event.target)) item.open = false;
  });
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape') {
    get('nav').classList.remove('open');
    header.classList.remove('menu-open');
    menu.setAttribute('aria-expanded', 'false');
    document.querySelectorAll('details').forEach(item => item.open = false);
  }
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
  if (event.persisted) chooseExploreTopics();
});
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
const showroom = get('#showroom');
if (showroom) {
  const deferredImages = [...showroom.querySelectorAll('img[data-src]')];
  const loadDeferredImages = () => {
    deferredImages.forEach(image => {
      image.loading = 'lazy';
      image.decoding = 'async';
      image.src = image.dataset.src;
      image.removeAttribute('data-src');
    });
  };
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || scrollY > 80) {
    loadDeferredImages();
  } else {
    const loadOnScroll = () => {
      if (scrollY <= 80) return;
      loadDeferredImages();
      removeEventListener('scroll', loadOnScroll);
    };
    addEventListener('scroll', loadOnScroll, {passive:true});
  }
}
if (showroom && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const stage = get('.sr-stage');
  const hall = get('.sr-hall');
  const beam = get('.sr-beam');
  const vig = get('.sr-vignette');
  const hero = get('.sr-hero');
  const wall = get('#sr-gallery');
  const bar = get('#sr-bar');
  const label = get('#sr-label');
  const jump = get('#sr-jump');
  const aisles = [...document.querySelectorAll('.sr-aisle')];
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const ease = t => 1 - Math.pow(1 - t, 3);
  const icoDown = '<svg class="ico" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="square" aria-hidden="true"><path d="M8 3V12.5M4 8.5L8 12.5L12 8.5"/></svg>';
  const icoDiag = '<svg class="ico" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="square" aria-hidden="true"><path d="M4 4L12 12M12 5.5V12H5.5"/></svg>';
  let mouseX = 0, mouseY = 0, mx = 0, my = 0, lastMode = '', rafId = 0;

  const progress = () => {
    const rect = showroom.getBoundingClientRect();
    const max = Math.max(1, showroom.offsetHeight - innerHeight);
    return clamp(-rect.top / max);
  };
  const isVisible = () => {
    const rect = showroom.getBoundingClientRect();
    return rect.bottom > -80 && rect.top < innerHeight + 80;
  };

  // Snap immediately to restored scroll position on reload / bfcache so there is zero whip
  let targetP = progress();
  let p = targetP;
  if (scrollY < 40) stage.classList.add('intro-anim');

  function apply() {
    const zEase = ease(p);
    const shiftX = -mx * 1.4;
    const shiftY = -my * 0.9;
    hall.style.transform = `translate3d(${shiftX.toFixed(3)}%,${shiftY.toFixed(3)}%,0) scale(${(1.02 + zEase * 1.48).toFixed(4)})`;
    beam.style.opacity = (0.35 + Math.sin(p * Math.PI) * 0.45).toFixed(3);
    beam.style.transform = `translate3d(${((p - 0.5) * 8).toFixed(2)}%,${(-p * 4).toFixed(2)}%,0) scale(${(1 + p * 0.25).toFixed(4)})`;
    vig.style.opacity = (1 - clamp((p - 0.08) / 0.55) * 0.62).toFixed(3);

    const heroOut = clamp(p / 0.28);
    hero.style.opacity = (1 - heroOut).toFixed(3);
    hero.style.transform = `translate3d(0,${(-heroOut * 60).toFixed(1)}px,0) scale(${(1 + heroOut * 0.08).toFixed(4)})`;
    hero.style.visibility = heroOut > 0.99 ? 'hidden' : 'visible';
    hero.style.pointerEvents = heroOut > 0.6 ? 'none' : 'auto';

    // Distant gallery wall stays hidden at entrance and zooms up cleanly on scroll
    const wallScale = 0.16 + Math.pow(p, 1.55) * 0.84;
    const wallLift = (1 - zEase) * 4;
    const tiltOn = innerWidth > 680 ? clamp((p - 0.55) / 0.45) : 0;
    const wallRotY = -mx * 3.5 * tiltOn;
    const wallRotX = my * 2 * tiltOn;
    const wallOp = innerWidth <= 680 ? clamp((p - 0.52) / 0.26) : clamp((p - 0.12) / 0.42);
    wall.style.transform = `translate3d(-50%,calc(-50% + ${wallLift.toFixed(2)}%),0) scale(${wallScale.toFixed(4)}) rotateY(${wallRotY.toFixed(2)}deg) rotateX(${wallRotX.toFixed(2)}deg)`;
    wall.style.opacity = wallOp.toFixed(3);
    wall.style.visibility = wallOp > 0.01 ? 'visible' : 'hidden';
    wall.classList.toggle('live', p > 0.72);

    // Side corridor panels (Road transportation & Private railway siding)
    const w = innerWidth;
    aisles.forEach(el => {
      const z0 = Number(el.dataset.z);
      const isLeft = el.classList.contains('left');
      const dir = isLeft ? -1 : 1;
      let vis, op;
      if (w <= 680) {
        // Clean flat side-by-side fade/lift on phone (no sideways clip or ghosting)
        const fadeIn = clamp((p - 0.14) / 0.14);
        const fadeOut = clamp((0.62 - p) / 0.14);
        vis = fadeIn * fadeOut;
        op = vis;
        const liftY = (0.5 - clamp((p - 0.14) / 0.48)) * 34;
        const sc = 0.94 + ease(clamp((p - 0.14) / 0.24)) * 0.06;
        el.style.top = '50%';
        el.style.left = isLeft ? '12px' : 'auto';
        el.style.right = isLeft ? 'auto' : '12px';
        el.style.transform = `translate3d(0,calc(-50% + ${liftY.toFixed(1)}px),0) scale(${sc.toFixed(3)})`;
      } else if (w <= 960) {
        const local = (p - (z0 - 0.28)) / 0.52;
        vis = clamp(local * 2.2) * clamp((1.15 - local) * 2.1);
        op = vis * 0.94;
        el.style.top = '50%';
        el.style.left = isLeft ? '50%' : 'auto';
        el.style.right = isLeft ? 'auto' : '50%';
        const xPct = dir * (14 + local * 38);
        const zPx = -420 + local * 780;
        const rot = -dir * (42 - local * 14);
        el.style.transform = `translate3d(${isLeft ? `calc(-100% + ${xPct.toFixed(2)}vw)` : `calc(100% + ${xPct.toFixed(2)}vw)`},-48%,${zPx.toFixed(0)}px) rotateY(${rot.toFixed(1)}deg)`;
      } else {
        const local = (p - (z0 - 0.28)) / 0.52;
        vis = clamp(local * 2.2) * clamp((1.15 - local) * 2.1);
        op = vis * 0.94;
        el.style.top = '50%';
        el.style.left = isLeft ? '50%' : 'auto';
        el.style.right = isLeft ? 'auto' : '50%';
        const xPct = dir * (22 + local * 38);
        const zPx = -520 + local * 940;
        const rot = -dir * (48 - local * 16);
        el.style.transform = `translate3d(${isLeft ? `calc(-100% + ${xPct.toFixed(2)}vw)` : `calc(100% + ${xPct.toFixed(2)}vw)`},-48%,${zPx.toFixed(0)}px) rotateY(${rot.toFixed(1)}deg)`;
      }
      el.style.opacity = op.toFixed(3);
      el.style.visibility = op > 0.01 ? 'visible' : 'hidden';
      el.classList.toggle('live', vis > 0.35);
    });

    bar.style.width = (p * 100).toFixed(1) + '%';
    const mode = p < 0.28 ? 'ent' : p < 0.78 ? 'cor' : p > 0.85 ? 'end' : 'wal';
    if (mode !== lastMode) {
      lastMode = mode;
      label.textContent = mode === 'ent' ? '01 / Entrance' : mode === 'cor' ? '02 / Corridor' : '03 / Gallery wall';
      jump.innerHTML = mode === 'end' ? `Continue ${icoDown}` : `Fly to gallery ${icoDiag}`;
    }
  }

  function tick() {
    rafId = 0;
    targetP = progress();
    const dp = targetP - p;
    const dx = mouseX - mx;
    const dy = mouseY - my;
    p += dp * 0.16;
    mx += dx * 0.1;
    my += dy * 0.1;
    if (Math.abs(dp) < 0.0004) p = targetP;
    if (Math.abs(dx) < 0.001) mx = mouseX;
    if (Math.abs(dy) < 0.001) my = mouseY;
    apply();
    if (p !== targetP || mx !== mouseX || my !== mouseY) kick();
  }
  function kick() {
    if (!rafId && !document.hidden) rafId = requestAnimationFrame(tick);
  }

  apply();
  function jumpToGallery() {
    const end = showroom.offsetTop + Math.max(0, showroom.offsetHeight - innerHeight);
    scrollTo({top: end, behavior: 'smooth'});
  }
  get('#sr-enter').onclick = jumpToGallery;
  jump.onclick = () => p > 0.85 ? get('#services').scrollIntoView({behavior:'smooth'}) : jumpToGallery();

  addEventListener('scroll', kick, {passive:true});
  addEventListener('resize', () => { p = targetP = progress(); apply(); }, {passive:true});
  addEventListener('pageshow', () => { p = targetP = progress(); apply(); }, {passive:true});
  addEventListener('pointermove', e => {
    mouseX = (e.clientX / innerWidth - 0.5) * 2;
    mouseY = (e.clientY / innerHeight - 0.5) * 2;
    if (isVisible()) kick();
  }, {passive:true});

  // Subtle dust motes drifting across the warehouse sunbeam (paused when offscreen/hidden)
  const canvas = get('#sr-dust');
  if (canvas) {
    const ctx = canvas.getContext('2d');
    const resize = () => {
      canvas.width = stage.clientWidth * Math.min(devicePixelRatio, 1.5);
      canvas.height = stage.clientHeight * Math.min(devicePixelRatio, 1.5);
    };
    resize();
    addEventListener('resize', resize, {passive:true});
    const motes = Array.from({length: 44}, () => ({
      x: Math.random(), y: Math.random(), r: 0.7 + Math.random() * 1.9,
      vx: 0.00008 + Math.random() * 0.00018, vy: -0.00012 - Math.random() * 0.0002,
      a: 0.14 + Math.random() * 0.42
    }));
    let dustRaf = 0;
    function dust() {
      dustRaf = 0;
      if (document.hidden || !isVisible()) return;
      const w = canvas.width, h = canvas.height;
      ctx.clearRect(0, 0, w, h);
      motes.forEach(m => {
        m.x = (m.x + m.vx + 1) % 1;
        m.y = (m.y + m.vy + 1) % 1;
        const px = m.x * w, py = m.y * h;
        const grad = ctx.createRadialGradient(px, py, 0, px, py, m.r * 3);
        grad.addColorStop(0, `rgba(255,244,218,${m.a})`);
        grad.addColorStop(1, 'rgba(255,244,218,0)');
        ctx.fillStyle = grad;
        ctx.beginPath();
        ctx.arc(px, py, m.r * 3, 0, Math.PI * 2);
        ctx.fill();
      });
      dustRaf = requestAnimationFrame(dust);
    }
    const startDust = () => { if (!dustRaf && !document.hidden && isVisible()) dustRaf = requestAnimationFrame(dust); };
    startDust();
    addEventListener('scroll', startDust, {passive:true});
    document.addEventListener('visibilitychange', startDust);
  }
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
  const sr = get('#showroom');
  const pastShowroom = sr ? scrollY > sr.offsetTop + sr.offsetHeight - innerHeight + 80 : true;
  chat.classList.toggle('show', pastShowroom);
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

// Editorial client reviews showcase (desktop + phone, 8s auto-advance + swipe + manual controls)
const revShowcase = get('.rev-showcase');
if (revShowcase) {
  const stage = revShowcase.querySelector('.rev-stage');
  const slides = [...revShowcase.querySelectorAll('.rev-slide')];
  const tabs = [...revShowcase.querySelectorAll('.rev-tab')];
  const prevBtn = revShowcase.querySelector('[data-rev-prev]');
  const nextBtn = revShowcase.querySelector('[data-rev-next]');
  const toggleBtn = revShowcase.querySelector('[data-rev-toggle]');
  const counter = revShowcase.querySelector('[data-rev-count]');
  const barWrap = revShowcase.querySelector('.rev-progress');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let index = 0;
  let paused = reduced;
  let hovering = false;
  let timer = null;
  let touchStartX = null;

  const fmt = n => String(n + 1).padStart(2, '0') + ' / ' + String(slides.length).padStart(2, '0');
  const resetBar = running => {
    if (!barWrap) return;
    barWrap.classList.remove('run');
    void barWrap.offsetWidth;
    if (running) barWrap.classList.add('run');
  };
  const updateUI = () => {
    if (counter) counter.textContent = fmt(index);
    if (toggleBtn) {
      toggleBtn.textContent = paused ? '▶' : 'Ⅱ';
      toggleBtn.setAttribute('aria-label', paused ? 'Play auto scroll' : 'Pause auto scroll');
    }
  };
  const goTo = next => {
    index = (next + slides.length) % slides.length;
    slides.forEach((s, i) => s.classList.toggle('active', i === index));
    tabs.forEach((t, i) => t.classList.toggle('active', i === index));
    if (tabs[index]) {
      const r = tabs[index].parentElement;
      const top = tabs[index].offsetTop;
      const bot = top + tabs[index].offsetHeight;
      if (top < r.scrollTop) r.scrollTop = top;
      else if (bot > r.scrollTop + r.clientHeight) r.scrollTop = bot - r.clientHeight;
    }
    updateUI();
  };
  tabs.forEach((tab, i) => {
    tab.onclick = () => { goTo(i); startTimer(); };
  });
  const stopTimer = () => {
    if (timer) { clearTimeout(timer); timer = null; }
    resetBar(false);
  };
  const startTimer = () => {
    stopTimer();
    if (!paused && !hovering && !document.hidden && slides.length > 1) {
      resetBar(true);
      timer = setTimeout(() => { goTo(index + 1); startTimer(); }, 8000);
    }
  };

  if (prevBtn) prevBtn.onclick = () => { goTo(index - 1); startTimer(); };
  if (nextBtn) nextBtn.onclick = () => { goTo(index + 1); startTimer(); };
  if (toggleBtn) toggleBtn.onclick = () => { paused = !paused; updateUI(); startTimer(); };

  revShowcase.addEventListener('pointerenter', () => { hovering = true; stopTimer(); });
  revShowcase.addEventListener('pointerleave', () => { hovering = false; startTimer(); });
  stage.addEventListener('touchstart', e => { touchStartX = e.touches[0].clientX; stopTimer(); }, {passive:true});
  stage.addEventListener('touchend', e => {
    if (touchStartX !== null) {
      const dx = e.changedTouches[0].clientX - touchStartX;
      if (Math.abs(dx) > 45) goTo(index + (dx < 0 ? 1 : -1));
      touchStartX = null;
    }
    startTimer();
  }, {passive:true});
  document.addEventListener('visibilitychange', () => document.hidden ? stopTimer() : startTimer());

  updateUI();
  startTimer();
}

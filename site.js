const get = selector => document.querySelector(selector);
const menu = get('#menu');
menu.onclick = () => menu.setAttribute('aria-expanded', get('nav').classList.toggle('open'));
document.addEventListener('click', event => {
  document.querySelectorAll('details').forEach(item => {
    if (!item.contains(event.target)) item.open = false;
  });
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape') {
    get('nav').classList.remove('open');
    menu.setAttribute('aria-expanded', 'false');
    document.querySelectorAll('details').forEach(item => item.open = false);
  }
});
const showroom = get('#showroom');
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
  let targetP = 0, p = 0, mouseX = 0, mouseY = 0, mx = 0, my = 0;

  const progress = () => {
    const rect = showroom.getBoundingClientRect();
    const max = Math.max(1, showroom.offsetHeight - innerHeight);
    return clamp(-rect.top / max);
  };

  function jumpToGallery() {
    const end = showroom.offsetTop + Math.max(0, showroom.offsetHeight - innerHeight);
    scrollTo({top: end, behavior: 'smooth'});
  }
  get('#sr-enter').onclick = jumpToGallery;
  jump.onclick = () => p > 0.85 ? get('#services').scrollIntoView({behavior:'smooth'}) : jumpToGallery();

  addEventListener('pointermove', e => {
    mouseX = (e.clientX / innerWidth - 0.5) * 2;
    mouseY = (e.clientY / innerHeight - 0.5) * 2;
  }, {passive:true});

  function render() {
    targetP = progress();
    p += (targetP - p) * 0.14;
    if (Math.abs(targetP - p) < 0.0005) p = targetP;
    mx += (mouseX - mx) * 0.08;
    my += (mouseY - my) * 0.08;

    const zEase = ease(p);
    const shiftX = -mx * 1.4;
    const shiftY = -my * 0.9;
    hall.style.transform = `translate3d(${shiftX}%,${shiftY}%,0) scale(${1.02 + zEase * 1.28})`;
    beam.style.opacity = (0.35 + Math.sin(p * Math.PI) * 0.45).toFixed(3);
    beam.style.transform = `translate3d(${(p - 0.5) * 8}%,${-p * 4}%,0) scale(${1 + p * 0.25})`;
    vig.style.opacity = (1 - clamp((p - 0.08) / 0.55) * 0.62).toFixed(3);

    const heroOut = clamp(p / 0.28);
    hero.style.opacity = (1 - heroOut).toFixed(3);
    hero.style.transform = `translate3d(0,${-heroOut * 60}px,0) scale(${1 + heroOut * 0.08})`;
    hero.style.pointerEvents = heroOut > 0.6 ? 'none' : 'auto';

    // Distant gallery wall materializes once hero clears and zooms up to the viewer
    const wallScale = 0.16 + Math.pow(p, 1.55) * 0.84;
    const wallLift = (1 - zEase) * 4;
    const tiltOn = innerWidth > 680 ? clamp((p - 0.55) / 0.45) : 0;
    const wallRotY = -mx * 3.5 * tiltOn;
    const wallRotX = my * 2 * tiltOn;
    wall.style.transform = `translate3d(-50%,calc(-50% + ${wallLift}%),0) scale(${wallScale.toFixed(4)}) rotateY(${wallRotY.toFixed(2)}deg) rotateX(${wallRotX.toFixed(2)}deg)`;
    wall.style.opacity = clamp((p - 0.12) / 0.42).toFixed(3);
    wall.classList.toggle('live', p > 0.72);

    // Side corridor panels glide past left & right in 3D perspective
    aisles.forEach(el => {
      const z0 = Number(el.dataset.z);
      const local = (p - (z0 - 0.28)) / 0.52;
      const vis = clamp(local * 2.2) * clamp((1.15 - local) * 2.1);
      const dir = el.classList.contains('left') ? -1 : 1;
      const xPct = dir * (22 + local * 38);
      const zPx = -520 + local * 940;
      const rot = -dir * (48 - local * 16);
      el.style.left = el.classList.contains('left') ? '50%' : 'auto';
      el.style.right = el.classList.contains('right') ? '50%' : 'auto';
      el.style.transform = `translate3d(${el.classList.contains('left') ? `calc(-100% + ${xPct}vw)` : `calc(100% + ${xPct}vw)`},-48%,${zPx.toFixed(0)}px) rotateY(${rot.toFixed(1)}deg)`;
      el.style.opacity = (vis * 0.92).toFixed(3);
      el.classList.toggle('live', vis > 0.35);
    });

    bar.style.width = (p * 100).toFixed(1) + '%';
    label.textContent = p < 0.28 ? '01 / Entrance' : p < 0.78 ? '02 / Corridor' : '03 / Gallery wall';
    jump.innerHTML = p > 0.85
      ? 'Continue <svg class="ico" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="square" aria-hidden="true"><path d="M8 3V12.5M4 8.5L8 12.5L12 8.5"/></svg>'
      : 'Fly to gallery <svg class="ico" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="square" aria-hidden="true"><path d="M4 4L12 12M12 5.5V12H5.5"/></svg>';
    requestAnimationFrame(render);
  }
  requestAnimationFrame(render);

  // Subtle dust motes drifting across the warehouse sunbeam
  const canvas = get('#sr-dust');
  if (canvas) {
    const ctx = canvas.getContext('2d');
    const resize = () => {
      canvas.width = stage.clientWidth * Math.min(devicePixelRatio, 1.5);
      canvas.height = stage.clientHeight * Math.min(devicePixelRatio, 1.5);
    };
    resize();
    addEventListener('resize', resize, {passive:true});
    const motes = Array.from({length: 48}, () => ({
      x: Math.random(), y: Math.random(), r: 0.7 + Math.random() * 1.9,
      vx: 0.00008 + Math.random() * 0.00018, vy: -0.00012 - Math.random() * 0.0002,
      a: 0.14 + Math.random() * 0.42
    }));
    (function dust() {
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
      requestAnimationFrame(dust);
    })();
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
function showChat() {
  const sr = get('#showroom');
  const pastShowroom = sr ? scrollY > sr.offsetTop + sr.offsetHeight - innerHeight + 80 : true;
  chat.classList.toggle('show', pastShowroom);
}
addEventListener('scroll', showChat, {passive:true});
showChat();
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

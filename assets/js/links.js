/* Página /links (bio das redes): origem do acesso, mensagens prontas, GA4 e toque. */
(function () {
  const WA = '5521960147576';
  const REDES = { ig: 'Instagram', tiktok: 'TikTok', yt: 'YouTube', fb: 'Facebook' };

  // Origem: ?src= tem prioridade; sem ele, tenta reconhecer o navegador interno do app.
  function origem() {
    const q = (new URLSearchParams(location.search).get('src') || '').toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, 20);
    if (q) return ({ instagram: 'ig', tt: 'tiktok', youtube: 'yt', facebook: 'fb' })[q] || q;
    const ua = navigator.userAgent;
    if (/Instagram/i.test(ua)) return 'ig';
    if (/TikTok|musical_ly|Bytedance/i.test(ua)) return 'tiktok';
    if (/FBAN|FBAV/i.test(ua)) return 'fb';
    return 'direto';
  }
  const src = origem();
  const rede = Object.prototype.hasOwnProperty.call(REDES, src) ? REDES[src] : '';

  // GA4: a fila já existe; o script do Google só baixa depois que a página abriu.
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { window.dataLayer.push(arguments); };
  window.gtag('js', new Date());
  // A rede aparece pronta nos relatórios de aquisição do GA4, sem cadastrar nada.
  window.gtag('config', 'G-JFD0B4B629', Object.assign({ src }, rede && { campaign_source: rede.toLowerCase(), campaign_medium: 'social', campaign_name: 'link_da_bio' }));
  function loadGA() {
    if (location.hostname === 'localhost') return; // preview não suja as métricas
    const s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=G-JFD0B4B629';
    document.head.appendChild(s);
  }
  if (document.readyState === 'complete') loadGA(); else window.addEventListener('load', loadGA);
  // link_click soma todos os toques; botao_<nome> conta cada botão na lista de eventos.
  function track(link_id) {
    window.gtag('event', 'link_click', { link_id, src });
    window.gtag('event', 'botao_' + link_id, { src });
  }

  document.querySelectorAll('[data-msg]').forEach(a => {
    const t = ['Olá!', rede && `Vim pelo ${rede}.`, a.dataset.msg].filter(Boolean).join(' ');
    a.href = `https://wa.me/${a.dataset.tel || WA}?text=${encodeURIComponent(t)}`;
  });

  document.addEventListener('click', e => {
    const a = e.target.closest('a[data-id]');
    if (a) track(a.dataset.id);
  });

  // Brilho no ponto do toque; no computador, segue o mouse.
  const luz = e => {
    const el = e.target.closest && e.target.closest('.g');
    if (!el) return;
    const r = el.getBoundingClientRect();
    el.style.setProperty('--x', e.clientX - r.left + 'px');
    el.style.setProperty('--y', e.clientY - r.top + 'px');
    el.classList.add('lit');
  };
  const apaga = () => document.querySelectorAll('.lit').forEach(x => x.classList.remove('lit'));
  document.addEventListener('pointerdown', luz, { passive: true });
  if (matchMedia('(hover:hover)').matches) document.addEventListener('pointermove', e => { apaga(); luz(e); }, { passive: true });
  ['pointerup', 'pointercancel'].forEach(t => document.addEventListener(t, () => setTimeout(apaga, 180), { passive: true }));
  window.addEventListener('pageshow', apaga);

  /* ---------- Rolagem ---------- */
  const mg = document.getElementById('dentro'), fotos = [...mg.querySelectorAll('.foto')], passos = [...mg.querySelectorAll('.passos i')], bar = document.getElementById('bar');
  const principal = document.querySelector('[data-id="whatsapp_consultor"]');
  const semMov = matchMedia('(prefers-reduced-motion:reduce)').matches;
  if (!semMov) mg.classList.add('preso');
  const vistas = new Set();
  function viu(secao) { if (!vistas.has(secao)) { vistas.add(secao); window.gtag('event', 'secao_vista', { secao, src }); } }
  let pend = 0;
  function rolar() {
    pend = 0;
    bar.classList.toggle('up', principal.getBoundingClientRect().bottom < 0);
    const r = mg.getBoundingClientRect(), vh = mg.firstElementChild.offsetHeight;
    if (r.top < innerHeight * .4) viu('laboratorio');
    if (r.bottom < innerHeight * .6) viu('o_que_aconteceu');
    if (semMov || r.top > innerHeight || r.bottom < 0) return;
    const p = Math.max(0, Math.min(.999, -r.top / (r.height - vh))) * fotos.length, n = Math.floor(p);
    fotos.forEach((x, i) => x.classList.toggle('on', i === n));
    passos.forEach((x, i) => x.style.setProperty('--p', Math.max(0, Math.min(1, p - i)).toFixed(3)));
    fotos[n].style.setProperty('--z', (1 + (p - n) * .16).toFixed(3)); // aproxima enquanto rola
  }
  window.addEventListener('scroll', () => { if (!pend) pend = requestAnimationFrame(rolar); }, { passive: true });
  rolar();

  /* ---------- Abertura do logo ----------
     O V aparece trincado e um ponto de solda percorre o traço, consertando.
     Dura cerca de 2 s, não bloqueia nada e se repete ao tocar no logo. */
  const box = document.getElementById('vidro'), logo = document.getElementById('v');
  const cv = document.getElementById('trinca'), fx = document.getElementById('faisca');
  const c = cv.getContext('2d'), f = fx.getContext('2d');
  if (!c || !f) return;
  const calmo = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const V = [['#FFFFFF', 'M618 703H795L1125 1264H948z'], ['#EEF0F5', 'M1125 907H1511L1130 1552 1043 1410 1229.5 1088z'], ['#F9B233', 'M1456 703H1632L1567 819H1395z']].map(([cor, d]) => [cor, new Path2D(d)]);
  let R = 30; // largura da solda, acompanha o tamanho do logo
  const TAU = Math.PI * 2;
  const TRACO = [[640, 720], [1037, 1264], [1130, 1480], [1310, 1040], [1520, 760]]; // caminho da solda sobre o V
  let W = 0, H = 0, dpr = 1, k = 1, lx = 0, ly = 0, pts = [], quadro = 0, antes = 0, espera = 0;
  let solda = null, fim = null, pronto = false, semente = 7;
  const rnd = () => { semente = (semente * 16807) % 2147483647; return semente / 2147483647; };

  function medir() {
    const r = box.getBoundingClientRect();
    W = r.width; H = r.height; dpr = Math.min(window.devicePixelRatio || 1, 3);
    [cv, fx].forEach(k => { k.width = Math.round(W * dpr); k.height = Math.round(H * dpr); });
    f.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function trincar(ix, iy) {
    c.setTransform(dpr, 0, 0, dpr, 0, 0);
    c.globalCompositeOperation = 'source-over';
    c.globalAlpha = 1;
    c.fillStyle = '#0E1014'; c.fillRect(0, 0, W, H);
    const b = box.getBoundingClientRect(), l = logo.getBoundingClientRect();
    k = l.width / 1014; R = Math.max(30, l.width * .24); lx = l.left - b.left; ly = l.top - b.top;
    const desenhaV = () => { c.translate(lx, ly); c.scale(k, k); c.translate(-618, -703); V.forEach(([cor, p]) => { c.fillStyle = cor; c.fill(p); }); };

    // Malha de cacos: raios irregulares x anéis irregulares a partir do impacto.
    const N = 15, aneis = [0, 13, 34, 66, 112, 176, 262, 380, 620];
    const ang = Array.from({ length: N }, (_, i) => (i + (rnd() - .5) * .72) / N * TAU);
    const m = aneis.map((r, j) => ang.map(a => {
      const q = r * (1 + (rnd() - .5) * .42), t = a + (rnd() - .5) * (j > 1 ? .1 : .3);
      return [ix + Math.cos(t) * q, iy + Math.sin(t) * q];
    }));
    for (let j = 0; j < aneis.length - 1; j++) for (let i = 0; i < N; i++) {
      const n = (i + 1) % N, q = [m[j][i], m[j + 1][i], m[j + 1][n], m[j][n]];
      // alguns cacos grandes se dividem na diagonal
      (j > 1 && rnd() < .45 ? [[q[0], q[1], q[2]], [q[0], q[2], q[3]]] : [q]).forEach(poli => {
        const forca = Math.max(.25, 1 - j * .11);
        c.save();
        c.beginPath(); poli.forEach((p, z) => z ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.closePath();
        c.clip();
        c.fillStyle = '#0E1014'; c.fillRect(0, 0, W, H);
        c.save();
        c.globalAlpha = .5 + rnd() * .4;
        c.translate(ix, iy); c.rotate((rnd() - .5) * .07 * forca); c.translate(-ix + (rnd() - .5) * 15 * forca, -iy + (rnd() - .5) * 15 * forca);
        desenhaV();
        c.restore();
        // reflexo de cada caco
        const [p, , o] = poli, gr = c.createLinearGradient(p[0], p[1], o[0], o[1]), br = rnd() * rnd() * .2 * forca + .008;
        gr.addColorStop(0, `rgba(205,218,240,${br})`); gr.addColorStop(1, 'rgba(205,218,240,0)');
        c.fillStyle = gr; c.fillRect(0, 0, W, H);
        c.restore();
      });
    }
    // Linhas: sombra + fio claro, mais finas longe do impacto.
    const fio = (p, q, j) => {
      const mx = (p[0] + q[0]) / 2 + (rnd() - .5) * 5, my = (p[1] + q[1]) / 2 + (rnd() - .5) * 5, a = Math.max(.1, .8 - j * .095);
      [[1.1, `rgba(0,0,0,${a * .8})`, 1.5], [0, `rgba(232,240,255,${a})`, Math.max(.45, 1.15 - j * .1)]].forEach(([d, cor, w]) => {
        c.beginPath(); c.moveTo(p[0] + d, p[1] + d); c.lineTo(mx + d, my + d); c.lineTo(q[0] + d, q[1] + d);
        c.strokeStyle = cor; c.lineWidth = w; c.stroke();
      });
    };
    for (let j = 0; j < aneis.length - 1; j++) for (let i = 0; i < N; i++) {
      fio(m[j][i], m[j + 1][i], j);
      if (j && rnd() < (j < 4 ? .85 : .5)) fio(m[j][i], m[j][(i + 1) % N], j + 1);
    }
    const im = c.createRadialGradient(ix, iy, 0, ix, iy, 26);
    im.addColorStop(0, 'rgba(240,246,255,.55)'); im.addColorStop(1, 'rgba(240,246,255,0)');
    c.fillStyle = im; c.fillRect(ix - 26, iy - 26, 52, 52);

    pronto = false; fim = null; solda = null;
    document.body.classList.remove('ok');
  }

  function apagar(x, y, r) {
    c.globalCompositeOperation = 'destination-out';
    const g = c.createRadialGradient(x, y, r * .35, x, y, r);
    g.addColorStop(0, '#000'); g.addColorStop(1, 'rgba(0,0,0,0)');
    c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill();
  }

  function ponto(e) { // posição ao longo do traço, de 0 a 1
    const n = TRACO.length - 1, i = Math.min(n - 1, Math.floor(e * n)), q = e * n - i;
    const [a, b] = [TRACO[i], TRACO[i + 1]];
    return [lx + (a[0] + (b[0] - a[0]) * q - 618) * k, ly + (a[1] + (b[1] - a[1]) * q - 703) * k];
  }

  function animar() { if (!quadro) quadro = requestAnimationFrame(passo); }
  function passo(t) {
    quadro = 0;
    const dt = Math.min(.05, antes ? (t - antes) / 1000 : .016); antes = t;
    f.clearRect(0, 0, W, H);
    f.globalCompositeOperation = 'lighter';
    if (solda) {
      const e0 = solda.t / .95; solda.t += dt;
      const e1 = Math.min(1, solda.t / .95);
      for (let i = 0; i <= 6; i++) apagar(...ponto(e0 + (e1 - e0) * i / 6), R);
      const [x, y] = ponto(e1), g = f.createRadialGradient(x, y, 0, x, y, 34);
      g.addColorStop(0, 'rgba(255,246,200,1)'); g.addColorStop(.16, 'rgba(255,213,0,.55)'); g.addColorStop(1, 'rgba(255,170,0,0)');
      f.fillStyle = g; f.fillRect(x - 34, y - 34, 68, 68);
      for (let i = 0; i < 3; i++) {
        const a = Math.random() * TAU, v = 30 + Math.random() * 110;
        pts.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v - 40, t: 0, d: .25 + Math.random() * .35 });
      }
      if (e1 === 1) { solda = null; fim = { x, y, t: 0 }; }
    }
    pts = pts.filter(p => (p.t += dt) < p.d);
    f.lineCap = 'round'; f.lineWidth = 1.4;
    pts.forEach(p => {
      p.vy += 420 * dt; p.x += p.vx * dt; p.y += p.vy * dt;
      f.strokeStyle = `rgba(255,${200 + 40 * (1 - p.t / p.d) | 0},90,${1 - p.t / p.d})`;
      f.beginPath(); f.moveTo(p.x, p.y); f.lineTo(p.x - p.vx * .028, p.y - p.vy * .028); f.stroke();
    });
    if (fim) {
      fim.t += dt;
      const e = Math.min(1, fim.t / .45);
      apagar(fim.x, fim.y, R + e * e * W * 1.5);
      document.body.classList.add('ok');
      if (e === 1) { c.globalCompositeOperation = 'source-over'; c.clearRect(0, 0, W, H); fim = null; pronto = true; }
    }
    if (pts.length || fim || solda) animar(); else { antes = 0; f.clearRect(0, 0, W, H); }
  }
  function consertar(ms) { clearTimeout(espera); espera = setTimeout(() => { solda = { t: 0 }; animar(); }, ms); }

  medir();
  if (calmo) { document.body.classList.add('ok'); return; }
  trincar(W * .55, H * .42);
  consertar(650);
  box.addEventListener('click', e => {
    if (!pronto) return;
    const r = box.getBoundingClientRect();
    medir();
    semente = 1 + Math.floor(Math.random() * 1e6);
    trincar(e.clientX - r.left, e.clientY - r.top);
    consertar(650);
  });
  let larg = innerWidth;
  window.addEventListener('resize', () => { // a barra do navegador muda só a altura: ignora
    if (innerWidth === larg) return;
    larg = innerWidth; medir();
    if (!pronto) { trincar(W * .55, H * .42); consertar(300); }
  });
})();

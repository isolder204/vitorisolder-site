/* Fluxo de orçamento guiado — abre em qualquer elemento com data-orc
   data-orc-dev="iphone|ipad|macbook|watch"  data-orc-prob="Texto do problema" */
(function () {
  const WA = '5521960147576';
  const MODELS = {"iphone":["iPhone 17 Pro Max","iPhone 17 Pro","iPhone 17 Air","iPhone 17","iPhone 16 Pro Max","iPhone 16 Pro","iPhone 16 Plus","iPhone 16","iPhone 15 Pro Max","iPhone 15 Pro","iPhone 15 Plus","iPhone 15","iPhone 14 Pro Max","iPhone 14 Pro","iPhone 14 Plus","iPhone 14","iPhone 13 Pro Max","iPhone 13 Pro","iPhone 13","iPhone 13 Mini","iPhone 12 Pro Max","iPhone 12 Pro","iPhone 12","iPhone 12 Mini","iPhone 11 Pro Max","iPhone 11 Pro","iPhone 11","iPhone XS Max","iPhone XS","iPhone XR","iPhone X"],"ipad":["iPad Pro 13\" M4","iPad Pro 11\" M4","iPad Pro 12,9\" M2","iPad Pro 11\" M2","iPad Pro 12,9\" M1","iPad Pro 11\" M1","iPad Pro 12,9\" 3ª gen","iPad Pro 11\" 2ª gen","iPad Pro 12,9\" 2ª gen","iPad Pro 11\" 1ª gen","iPad Air 13\" M3","iPad Air 11\" M3","iPad Air 13\" M2","iPad Air 11\" M2","iPad Air 5ª geração","iPad Air 4ª geração","iPad Mini 7ª geração","iPad Mini 6ª geração","iPad 10ª geração","iPad 9ª geração","iPad 8ª geração","iPad 7ª geração"],"macbook":["MacBook Pro 16\" M4","MacBook Pro 14\" M4","MacBook Pro 16\" M3","MacBook Pro 14\" M3","MacBook Pro 16\" M2","MacBook Pro 14\" M2","MacBook Pro 13\" M2","MacBook Pro 16\" M1","MacBook Pro 14\" M1","MacBook Pro 13\" M1","MacBook Air 15\" M3","MacBook Air 13\" M3","MacBook Air 15\" M2","MacBook Air 13\" M2","MacBook Air 13\" M1","MacBook Pro 16\" 2019","MacBook Pro 15\" Intel","MacBook Pro 13\" Intel","MacBook Air 13\" Intel","MacBook Air Retina 13\"","MacBook Pro 15\" Retina","MacBook Pro 13\" Retina","MacBook 12\""],"watch":["Apple Watch Ultra 3","Apple Watch Ultra 2","Apple Watch Ultra","Series 11 46mm","Series 11 42mm","Series 10 46mm","Series 10 42mm","Series 9 45mm","Series 9 41mm","Series 8 45mm","Series 8 41mm","Series 7 45mm","Series 7 41mm","Series 6 44mm","Series 6 40mm","Series 5 44mm","Series 5 40mm","Series 4 44mm","Series 4 40mm","Apple Watch SE 3ª geração 44mm","Apple Watch SE 3ª geração 40mm","Apple Watch SE 2ª geração 44mm","Apple Watch SE 2ª geração 40mm","Apple Watch SE 1ª geração 44mm","Apple Watch SE 1ª geração 40mm"]};
  const DEVS = [
    ['iphone', 'iPhone', 'Do X ao 17 Pro Max', '<rect x="11" y="3" width="18" height="34" rx="4"/><path d="M17 7h6"/>'],
    ['ipad', 'iPad', 'Pro, Air e Mini', '<rect x="7" y="4" width="26" height="32" rx="3"/><circle cx="20" cy="32" r=".8"/>'],
    ['macbook', 'MacBook', 'Air e Pro, Intel e M', '<rect x="7" y="9" width="26" height="17" rx="2"/><path d="M3 30h34l-2 3H5z"/>'],
    ['watch', 'Apple Watch', 'Series, SE e Ultra', '<rect x="11" y="10" width="18" height="20" rx="5"/><path d="M14 10l1-6h10l1 6M14 30l1 6h10l1-6"/>']
  ];
  const PROBS = [
    ['Tela quebrada', '<rect x="11" y="3" width="18" height="34" rx="4"/><path d="M15 10l5 6-3 3 6 7"/>'],
    ['Bateria viciada', '<rect x="5" y="13" width="27" height="14" rx="3"/><path d="M35 18v4M10 17v6"/>'],
    ['Não liga', '<path d="M20 6v13"/><path d="M12.5 11a12 12 0 1 0 15 0"/>'],
    ['Molhou', '<path d="M20 5c6 8 10 13 10 19a10 10 0 0 1-20 0c0-6 4-11 10-19z"/>'],
    ['Face ID ou câmera', '<path d="M6 13V9a3 3 0 0 1 3-3h4M27 6h4a3 3 0 0 1 3 3v4M34 27v4a3 3 0 0 1-3 3h-4M13 34H9a3 3 0 0 1-3-3v-4"/><path d="M15 15v3M25 15v3M20 16v6h-2M15 26c3 2.5 7 2.5 10 0"/>'],
    ['Não carrega', '<path d="M22 4 10 22h9l-2 14 13-19h-9z"/>'],
    ['Sem som ou microfone', '<path d="M8 16v8h6l8 7V9l-8 7z"/><path d="M27 15a7 7 0 0 1 0 10M31 11a12 12 0 0 1 0 18"/>'],
    ['Outro problema', '<circle cx="11" cy="20" r="1.6"/><circle cx="20" cy="20" r="1.6"/><circle cx="29" cy="20" r="1.6"/>']
  ];
  const svg = p => `<svg viewBox="0 0 40 40" aria-hidden="true">${p}</svg>`;
  const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  const root = document.createElement('div');
  root.className = 'orc';
  root.setAttribute('role', 'dialog');
  root.setAttribute('aria-modal', 'true');
  root.setAttribute('aria-label', 'Orçamento grátis');
  root.innerHTML = `
    <div class="orc-bg" data-x></div>
    <div class="orc-card">
      <div class="orc-top">
        <button class="orc-back" type="button" aria-label="Voltar">‹</button>
        <span class="orc-title">Orçamento grátis</span>
        <button class="orc-close" type="button" data-x aria-label="Fechar">×</button>
      </div>
      <div class="orc-prog"><i></i></div>
      <div class="orc-body">
        <section data-s="dev"><h3>Qual é o seu aparelho?</h3><p>O orçamento é grátis e sem compromisso.</p><div class="orc-opts">${DEVS.map(([k, n, s, p]) => `<button type="button" class="orc-opt" data-dev="${k}">${svg(p)}<b>${n}</b><small>${s}</small></button>`).join('')}</div></section>
        <section data-s="model"><h3>Qual modelo?</h3><p>Não sabe? Tudo bem, a gente identifica.</p><label class="orc-search"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="6"/><path d="m13 13 5 5"/></svg><input type="search" placeholder="Buscar modelo" autocomplete="off" /></label><div class="orc-list"></div></section>
        <section data-s="prob"><h3>O que aconteceu?</h3><p>Escolha o que mais se parece.</p><div class="orc-opts">${PROBS.map(([n, p]) => `<button type="button" class="orc-opt" data-prob="${n}">${svg(p)}<b>${n}</b></button>`).join('')}</div></section>
        <section data-s="info"><h3>Quer contar mais?</h3><p>Opcional, mas ajuda a gente a responder mais rápido.</p><label class="orc-lab">O que aconteceu<textarea rows="4" placeholder="Ex.: caiu no chão e a tela ficou preta, mas ainda vibra"></textarea></label><label class="orc-lab">Seu nome<input type="text" autocomplete="given-name" placeholder="Como podemos te chamar?" /></label><button type="button" class="orc-next">Continuar</button></section>
        <section data-s="sum"><h3>Tudo certo.</h3><p>Confira e envie. A mensagem já vai pronta para o nosso WhatsApp.</p><div class="orc-sum"></div><a class="orc-send" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> Enviar pelo WhatsApp</a><small class="orc-note">Resposta em segundos, 24h · Orçamento no mesmo dia</small><p class="orc-pay"><i class="fa-brands fa-pix"></i> Pix com 5% off · cartão em até 12x · débito ou dinheiro</p></section>
      </div>
      <a class="orc-direct" target="_blank" rel="noopener">Prefiro falar direto no WhatsApp ›</a>
    </div>`;
  document.body.appendChild(root);

  const $ = s => root.querySelector(s);
  const S = {};
  let order = [], idx = 0, lastFocus = null, origem = '', enviado = false;
  function track(ev, params) {
    try { if (typeof window.gtag === 'function') window.gtag('event', ev, Object.assign({ pagina: location.pathname, origem }, params || {})); } catch (e) {}
  }
  const search = $('[data-s="model"] input'), list = $('.orc-list'), desc = $('[data-s="info"] textarea'), name = $('[data-s="info"] input');

  function devName() { return (DEVS.find(d => d[0] === S.dev) || [])[1] || ''; }
  function fullModel() {
    if (!S.model) return devName();
    if (S.model === 'Não sei o modelo') return `${devName()} (não sei o modelo)`;
    return S.model.startsWith(devName().split(' ')[0]) ? S.model : `${devName()} ${S.model}`;
  }
  function message() {
    const m = ['Olá! Gostaria de um orçamento.'];
    if (S.dev) { m.push(''); m.push(`Aparelho: ${fullModel()}`); }
    if (S.prob) m.push(`Problema: ${S.prob}`);
    if (desc.value.trim()) m.push(`Detalhes: ${desc.value.trim()}`);
    if (name.value.trim()) m.push(`Nome: ${name.value.trim()}`);
    return `https://wa.me/${WA}?text=${encodeURIComponent(m.join('\n'))}`;
  }
  function plan() {
    order = [];
    if (!S.presetDev) order.push('dev');
    order.push('model');
    if (!S.presetProb) order.push('prob');
    order.push('info', 'sum');
  }
  function show(i, dir) {
    idx = Math.max(0, Math.min(order.length - 1, i));
    const key = order[idx];
    root.querySelectorAll('section').forEach(s => {
      const on = s.dataset.s === key;
      s.classList.toggle('on', on);
      s.classList.toggle('rev', on && dir < 0);
    });
    $('.orc-prog i').style.width = ((idx + 1) / order.length * 100) + '%';
    $('.orc-back').classList.toggle('show', idx > 0);
    $('.orc-body').scrollTop = 0;
    $('.orc-direct').href = message();
    $('.orc-direct').style.display = key === 'sum' ? 'none' : '';
    if (key === 'model') { search.value = ''; renderModels(''); if (matchMedia('(pointer:fine)').matches) setTimeout(() => search.focus(), 250); }
    if (key === 'sum') renderSum();
    track('orcamento_passo', { passo: key, numero: idx + 1 });
  }
  function next() { show(idx + 1, 1); }
  function renderModels(q) {
    const norm = t => t.toLowerCase().normalize('NFD').replace(/[̀-ͯ"]/g, '');
    const terms = norm(q).split(/\s+/).filter(Boolean);
    const items = (MODELS[S.dev] || []).filter(m => terms.every(t => norm(m).includes(t)));
    list.innerHTML = `<button type="button" class="unk" data-model="Não sei o modelo">Não sei o modelo</button>` + items.map(m => `<button type="button" data-model="${esc(m)}">${esc(m)}</button>`).join('');
  }
  function renderSum() {
    const rows = [['Aparelho', fullModel(), 'dev'], ['Problema', S.prob, 'prob']];
    if (desc.value.trim()) rows.push(['Detalhes', desc.value.trim(), 'info']);
    if (name.value.trim()) rows.push(['Nome', name.value.trim(), 'info']);
    $('.orc-sum').innerHTML = rows.map(([k, v, s]) => `<div><span>${k}</span><b>${esc(v)}</b><button type="button" data-goto="${s}">Alterar</button></div>`).join('');
    $('.orc-send').href = message();
  }
  function open(opts) {
    lastFocus = document.activeElement;
    enviado = false;
    Object.assign(S, { dev: opts.dev || null, model: '', prob: opts.prob || '', presetDev: !!opts.dev, presetProb: !!opts.prob });
    desc.value = ''; name.value = '';
    root.querySelectorAll('.orc-opt').forEach(o => o.classList.remove('sel'));
    plan();
    root.classList.add('open');
    document.documentElement.classList.add('orc-lock');
    track('orcamento_aberto', { aparelho_pre: S.dev || '', problema_pre: S.prob || '' });
    show(0, 1);
    setTimeout(() => $('.orc-close').focus({ preventScroll: true }), 50);
  }
  function close() {
    if (!enviado) track('orcamento_fechado', { passo: order[idx] || '' });
    root.classList.remove('open');
    document.documentElement.classList.remove('orc-lock');
    if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true });
  }

  document.addEventListener('click', e => {
    const t = e.target.closest('[data-orc]');
    if (!t) return;
    e.preventDefault();
    const sec = t.closest('section[id], section[class]');
    origem = (sec ? (sec.id || sec.className.split(' ')[0]) : (t.closest('nav') ? 'menu' : 'pagina')) + ' · ' + ((t.querySelector('b, h4') || t).textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40);
    open({ dev: t.dataset.orcDev, prob: t.dataset.orcProb });
  });
  root.querySelectorAll('[data-x]').forEach(b => b.addEventListener('click', close));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && root.classList.contains('open')) close(); });
  $('.orc-back').addEventListener('click', () => show(idx - 1, -1));
  $('[data-s="dev"]').addEventListener('click', e => {
    const b = e.target.closest('.orc-opt'); if (!b) return;
    S.dev = b.dataset.dev; S.model = '';
    root.querySelectorAll('[data-s="dev"] .orc-opt').forEach(o => o.classList.toggle('sel', o === b));
    setTimeout(next, 160);
  });
  search.addEventListener('input', () => renderModels(search.value));
  list.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; S.model = b.dataset.model; next(); });
  $('[data-s="prob"]').addEventListener('click', e => {
    const b = e.target.closest('.orc-opt'); if (!b) return;
    S.prob = b.dataset.prob;
    root.querySelectorAll('[data-s="prob"] .orc-opt').forEach(o => o.classList.toggle('sel', o === b));
    setTimeout(next, 160);
  });
  $('.orc-next').addEventListener('click', next);
  $('.orc-send').addEventListener('click', () => {
    enviado = true;
    track('orcamento_enviado', { aparelho: devName(), modelo: S.model || '', problema: S.prob || '' });
    track('generate_lead', { method: 'orcamento_guiado' });
    setTimeout(close, 300);
  });
  $('.orc-direct').addEventListener('click', () => {
    enviado = true;
    track('orcamento_direto', { passo: order[idx] || '', aparelho: devName(), problema: S.prob || '' });
    setTimeout(close, 300);
  });
  $('.orc-sum').addEventListener('click', e => {
    const b = e.target.closest('[data-goto]'); if (!b) return;
    let k = b.dataset.goto;
    if (k === 'dev' && S.presetDev) { S.presetDev = false; plan(); }
    if (k === 'prob' && S.presetProb) { S.presetProb = false; plan(); }
    show(order.indexOf(k), -1);
  });
})();

"""Aplica o modelo de artigo do blog (Fase 0) aos artigos existentes.

Idempotente: blocos gerados ficam entre marcadores <!--ax:...--> e são
substituídos a cada execução. Rode da raiz do site:  python3 .claude/blog_modelo.py
"""
import json, os, re, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WA = 'https://wa.me/5521960147576?text='

POSTS = {
 'iphone-nao-carrega-o-que-fazer': dict(
  curto='iPhone não carrega: cabo, conector ou placa?', thumb='blog-placa-iphone-defeito.jpg'),
 'iphone-caiu-na-agua-o-que-fazer': dict(
  curto='iPhone caiu na água: o que fazer agora', thumb='blog-molhado-aberto.jpg'),
 'troca-de-bateria-iphone-quando-trocar-e-como-funciona': dict(
  curto='Troca de bateria do iPhone: quando trocar', thumb='blog-bateria-aberta.jpg'),
 'reparo-de-placa-logica-iphone-macbook-microssoldagem': dict(
  curto='Reparo de placa lógica: quando vale a pena', thumb='blog-tecnico-trabalhando.jpg'),
 'troca-de-vidro-iphone-preserva-tela-original': dict(
  curto='Troca de vidro do iPhone sem trocar a tela', thumb='blog-vidro-trincado.jpg'),
 'troca-de-vidro-apple-watch-preserva-tela-oled': dict(
  curto='Troca de vidro do Apple Watch', thumb='blog-watch.jpg'),
 'ipad-nao-liga-falha-chip-carga-hydra': dict(
  curto='iPad não liga nem carrega: chip Hydra', thumb='blog-ipad.jpg'),
 'macbook-molhou-recuperacao-placa-logica': dict(
  curto='MacBook molhou: recuperação da placa', thumb='blog-macbook.jpg'),
}

ART = {
 'iphone-nao-carrega-o-que-fazer': dict(
  h1='iPhone não carrega: cabo, conector ou placa?',
  dev='iphone', prob='Não carrega', svc=('/iphone', 'Reparo de iPhone'),
  wa='Olá! Meu iPhone não está carregando e gostaria de um diagnóstico.',
  tldr=[
   'Comece pelo simples: <strong>outro cabo e outra fonte certificados</strong>, outra tomada e um reinício forçado.',
   'Olhe o conector com uma lanterna: fiapos e poeira no fundo da porta são causa frequente de mau contato.',
   'Carrega sem fio, mas não no cabo? O problema costuma estar no conector ou no <strong>chip que controla a porta (Hydra)</strong>.',
   'Não carrega de jeito nenhum nem liga? É caso de bancada — e o diagnóstico é gratuito.',
  ],
  rel=['ipad-nao-liga-falha-chip-carga-hydra', 'troca-de-bateria-iphone-quando-trocar-e-como-funciona', 'iphone-caiu-na-agua-o-que-fazer'],
  faq=[
   ('Por que meu iPhone não está carregando?',
    'As causas mais comuns são cabo ou fonte com defeito, sujeira no conector, umidade na porta, bateria em descarga profunda e falha no chip que controla a carga (Hydra). Teste outro cabo, outra fonte e outra tomada; se não resolver, o diagnóstico na bancada separa uma causa da outra.'),
   ('Por que o iPhone para de carregar em 80%?',
    'Na maioria das vezes é configuração: o Carregamento Otimizado segura a carga em 80% por um tempo e, nos iPhone 15 e posteriores, existe um limite de carga ajustável entre 80% e 100%, em Ajustes › Bateria › Saúde e Carregamento. Quando o iPhone está quente, o sistema também limita a carga acima de 80%.'),
   ('O que significa “Este acessório pode não ser compatível”?',
    'Que o iPhone não reconheceu o cabo. Pode ser um cabo sem certificação, sujeira nos contatos ou falha no chip que controla a porta. Se a mensagem aparece até com cabo original, vale um diagnóstico.'),
   ('Posso limpar o conector do iPhone em casa?',
    'Com cuidado: desligue o iPhone, ilumine a porta com uma lanterna e nunca use alfinete, clipe ou outro objeto de metal, que pode riscar os contatos ou causar curto. Se a sujeira estiver compactada no fundo, a limpeza segura é feita no laboratório, sob microscópio.'),
   ('Trocar o conector ou o chip de carga apaga meus dados?',
    'Não. O reparo é feito no conector ou na placa por microssoldagem, sem mexer no armazenamento. Fotos, apps e Face ID continuam como estavam.'),
   ('Não moro em Itaguaí. Posso enviar o iPhone?',
    'Pode. Recebemos aparelhos de todo o Brasil pelos Correios. Na página Enviar seu aparelho está o passo a passo de embalagem e o endereço; você acompanha cada etapa pelo link do reparo.'),
  ]),
 'iphone-caiu-na-agua-o-que-fazer': dict(
  h1='iPhone caiu na água: o que fazer agora',
  dev='iphone', prob='Molhou', svc=('/iphone', 'Reparo de iPhone'),
  wa='Olá! Meu iPhone molhou e preciso de ajuda.',
  tldr=None,  # o bloco de emergência do próprio artigo já cumpre esse papel
  rel=['reparo-de-placa-logica-iphone-macbook-microssoldagem', 'troca-de-bateria-iphone-quando-trocar-e-como-funciona', 'macbook-molhou-recuperacao-placa-logica'],
  faq=[
   ('Colocar o iPhone no arroz funciona?',
    'Não. O arroz não tira a umidade de dentro da placa e ainda pode soltar amido e partículas no conector. A própria Apple orienta a não usar arroz. Desligue o iPhone, seque por fora e procure um laboratório o quanto antes.'),
   ('O que significa o alerta “Líquido detectado no conector”?',
    'É uma proteção do iOS: ele bloqueia a carga por cabo enquanto houver umidade na porta. Tire o cabo, bata o iPhone de leve com o conector para baixo e deixe secar em lugar arejado por pelo menos 30 minutos (pode levar até 24 horas). Se o alerta não sumir, pode haver oxidação no conector e vale um diagnóstico.'),
   ('Meu iPhone é IP68. Ele pode molhar?',
    'A certificação IP67 ou IP68 indica resistência à água em teste de laboratório, com água parada e aparelho novo. Com o uso, as vedações se desgastam, e água do mar, piscina e bebidas são mais agressivas. A garantia da Apple não cobre dano por líquido.'),
   ('Dá para recuperar um iPhone que ficou dias na água?',
    'Muitas vezes, sim — principalmente se ele ficou desligado nesse período. O resultado depende do tempo, do tipo de líquido e de o aparelho ter sido ligado ou carregado depois. O orçamento sai no mesmo dia e só fazemos o reparo com a sua aprovação.'),
   ('Não moro em Itaguaí. Posso enviar o iPhone?',
    'Pode. Recebemos aparelhos de todo o Brasil pelos Correios. Na página Enviar seu aparelho está o passo a passo de embalagem e o endereço; você acompanha cada etapa pelo link do reparo.'),
  ]),
 'troca-de-bateria-iphone-quando-trocar-e-como-funciona': dict(
  h1='Troca de bateria do iPhone: quando trocar e como funciona',
  dev='iphone', prob='Bateria viciada', svc=('/iphone', 'Reparo de iPhone'),
  wa='Olá! Quero trocar a bateria do meu iPhone.',
  tldr=[
   'Veja em <strong>Ajustes › Bateria › Saúde e Carregamento</strong>. Abaixo de 80%, a troca costuma resolver de vez.',
   'Sinais de troca: descarrega rápido, desliga com carga, esquenta ou ficou lento.',
   '<strong>Bateria inchada</strong> (tela levantando) é urgência: pare de usar e procure um técnico.',
   'Temos três planos — Fix, Premium e Select — que mudam o que aparece nos Ajustes depois da troca.',
  ],
  rel=['troca-de-vidro-iphone-preserva-tela-original', 'iphone-caiu-na-agua-o-que-fazer', 'reparo-de-placa-logica-iphone-macbook-microssoldagem'],
  faq=[
   ('Com quantos por cento de saúde devo trocar a bateria do iPhone?',
    'Abaixo de 80% a autonomia já cai bastante e a troca costuma valer a pena. Entre 80% e 85% depende do seu uso. Se o próprio iPhone mostrar o aviso de serviço, é hora de trocar.'),
   ('Vai aparecer “Peça desconhecida” depois da troca?',
    'Depende do plano. No Fix, a bateria funciona normalmente, mas o iOS mostra a mensagem e não exibe os ciclos. No Premium, a saúde e os ciclos aparecem normalmente e pode surgir só um aviso discreto de peça trocada. No Select, a experiência é igual à da bateria original, sem mensagens.'),
   ('Quanto tempo demora a troca de bateria?',
    'O orçamento sai no mesmo dia e o reparo leva, em média, 1 dia. Antes de abrir o aparelho, confirmamos que o problema é mesmo a bateria.'),
   ('A troca de bateria tem garantia?',
    'Sim: 6 meses de garantia no serviço, com laudo técnico. O pagamento pode ser no Pix, com 5% de desconto, ou no cartão em até 12x.'),
  ]),
 'reparo-de-placa-logica-iphone-macbook-microssoldagem': dict(
  h1='Reparo de placa lógica: o que é e quando vale a pena',
  dev=None, prob='Não liga', svc=('/iphone', 'Reparo de iPhone'), svc2=('/macbook', 'Reparo de MacBook'),
  wa='Olá! Quero um diagnóstico de reparo de placa.',
  tldr=[
   'Reparo de placa é consertar o componente com defeito (chip, capacitor, trilha) por microssoldagem, em vez de trocar o aparelho.',
   'Resolve muitos casos de “não liga”, “não carrega”, aparelho molhado e travado na maçã.',
   'Na maioria dos reparos, <strong>seus dados continuam no aparelho</strong>.',
   'Nem tudo tem conserto: o diagnóstico vem antes, e você só aprova se fizer sentido.',
  ],
  rel=['iphone-nao-carrega-o-que-fazer', 'iphone-caiu-na-agua-o-que-fazer', 'macbook-molhou-recuperacao-placa-logica'],
  faq=[
   ('Reparo de placa apaga meus dados?',
    'Na grande maioria dos casos, não. O chip de armazenamento continua na placa e não é acessado. O risco só existe quando o próprio chip de armazenamento é o componente com defeito — e nesse caso avisamos antes de qualquer procedimento.'),
   ('Vale mais a pena consertar a placa ou comprar outro aparelho?',
    'Depende do modelo e do defeito. O reparo costuma custar uma fração de um aparelho novo e mantém seus dados, apps e Face ID originais. Fazemos o diagnóstico e passamos o orçamento para você decidir.'),
   ('Quais defeitos têm solução com reparo de placa?',
    'Os mais comuns são: aparelho que não liga ou não carrega, dano por líquido, reinício em loop ou travado na maçã, sem Wi-Fi ou sem sinal, e MacBook que liga sem imagem.'),
   ('O reparo de placa tem garantia?',
    'Sim: 6 meses de garantia, com laudo técnico do que foi feito.'),
  ]),
 'troca-de-vidro-iphone-preserva-tela-original': dict(
  h1='Troca de vidro do iPhone sem trocar a tela',
  dev='iphone', prob='Tela quebrada', svc=('/iphone', 'Reparo de iPhone'),
  wa='Olá! O vidro do meu iPhone trincou e quero saber se dá para trocar só o vidro.',
  tldr=[
   'Se o vidro trincou mas a <strong>imagem e o toque estão perfeitos</strong>, dá para trocar só o vidro e manter o OLED original.',
   'Manchas, linhas, áreas sem toque ou tela preta indicam dano no display: aí é troca da tela completa.',
   'Trocar só o vidro custa menos que trocar a tela e preserva cor, brilho e True Tone de fábrica.',
   'Orçamento no mesmo dia, reparo em média de 1 dia e 6 meses de garantia.',
  ],
  rel=['troca-de-bateria-iphone-quando-trocar-e-como-funciona', 'troca-de-vidro-apple-watch-preserva-tela-oled', 'reparo-de-placa-logica-iphone-macbook-microssoldagem'],
  faq=[
   ('Como saber se dá para trocar só o vidro do iPhone?',
    'Se a imagem aparece normal, sem manchas, linhas ou pixels mortos, e o toque responde em toda a tela, o display está íntegro e a troca só do vidro é possível. Confirmamos isso no diagnóstico antes de qualquer procedimento.'),
   ('Trocar só o vidro é pior que trocar a tela inteira?',
    'Não, quando bem feito. O display OLED original continua no lugar, com a calibração de fábrica. O que importa é o processo: separação com temperatura controlada, limpeza completa do adesivo e laminação a vácuo.'),
   ('Quanto custa a troca de vidro do iPhone?',
    'Depende do modelo. Mande o modelo pelo WhatsApp ou pelo orçamento rápido e passamos o valor da troca de vidro e da troca de tela, para você comparar.'),
   ('A troca de vidro tem garantia?',
    'Sim: 6 meses de garantia no serviço. O pagamento pode ser no Pix, com 5% de desconto, ou no cartão em até 12x.'),
  ]),
 'troca-de-vidro-apple-watch-preserva-tela-oled': dict(
  h1='Troca de vidro do Apple Watch preservando a tela original',
  dev='watch', prob='Tela quebrada', svc=('/watch', 'Reparo de Apple Watch'),
  wa='Olá! Li o artigo sobre troca de vidro do Apple Watch e gostaria de um orçamento.',
  tldr=[
   'Se só o vidro trincou, trocamos <strong>apenas o vidro</strong> e mantemos a tela OLED original do relógio.',
   'Trocar o conjunto por uma tela de reposição costuma piorar cor, brilho e o modo Always On.',
   'Se a tela também foi danificada (manchas, linhas), isso aparece no diagnóstico e é orçado à parte.',
   'Orçamento no mesmo dia, reparo em média de 1 dia, laudo técnico e 6 meses de garantia.',
  ],
  rel=['troca-de-vidro-iphone-preserva-tela-original', 'reparo-de-placa-logica-iphone-macbook-microssoldagem'],
  faq=[
   ('Dá para trocar só o vidro do Apple Watch?',
    'Sim, quando a imagem e o toque continuam funcionando normalmente. Separamos o vidro trincado sob microscópio e aplicamos o novo sobre a tela OLED original.'),
   ('Qual a diferença entre trocar o vidro e trocar a tela do Apple Watch?',
    'Na troca de vidro, a tela OLED de fábrica continua no relógio. Na troca do conjunto, ela é substituída por uma tela de reposição, que costuma ter cor, brilho e consumo diferentes.'),
   ('Quanto tempo leva a troca de vidro do Apple Watch?',
    'O orçamento sai no mesmo dia e o reparo leva, em média, 1 dia, com laudo técnico e 6 meses de garantia.'),
   ('Posso enviar meu Apple Watch pelos Correios?',
    'Pode. Recebemos de todo o Brasil. Fale com a gente pelo WhatsApp antes de enviar para receber as orientações de embalagem, ou veja o passo a passo na página Enviar seu aparelho.'),
  ]),
 'ipad-nao-liga-falha-chip-carga-hydra': dict(
  h1='iPad não liga nem carrega: o chip de carga Hydra',
  dev='ipad', prob='Não carrega', svc=('/ipad', 'Reparo de iPad'),
  wa='Olá! Meu iPad não liga e gostaria de um diagnóstico.',
  tldr=[
   'iPad sem queda nem contato com líquido que parou de carregar e ligar: na maioria dos casos é o <strong>chip de carga (Hydra)</strong>.',
   'A solução é reparo de placa — trocar o chip por microssoldagem —, não trocar o iPad.',
   'Não deixe dias na tomada esperando “reativar”: a bateria pode entrar em descarga profunda.',
   'Diagnóstico antes de qualquer custo; você só aprova se fizer sentido.',
  ],
  rel=['iphone-nao-carrega-o-que-fazer', 'reparo-de-placa-logica-iphone-macbook-microssoldagem', 'macbook-molhou-recuperacao-placa-logica'],
  faq=[
   ('Por que meu iPad não liga nem carrega?',
    'As causas mais comuns são o chip de carga (Hydra), a bateria em descarga profunda, o conector ou o cabo e carregador. O diagnóstico com fonte de bancada separa uma coisa da outra.'),
   ('O que faz o chip Hydra do iPad?',
    'Ele controla a porta USB-C e a carga: negocia com o carregador, regula a tensão para a bateria e avisa o sistema que há energia conectada. Quando falha, o iPad simplesmente não reconhece o carregador.'),
   ('Tem conserto ou preciso comprar outro iPad?',
    'Na maioria dos casos tem conserto: o chip é substituído por microssoldagem e o iPad volta a carregar, com seus dados preservados.'),
   ('Meu iPad é Lightning. Vocês atendem?',
    'Sim. Nos modelos com Lightning o componente de carga é outro, mas o protocolo de diagnóstico é parecido.'),
  ]),
 'macbook-molhou-recuperacao-placa-logica': dict(
  h1='MacBook molhou: como recuperamos a placa lógica',
  dev='macbook', prob='Molhou', svc=('/macbook', 'Reparo de MacBook'),
  wa='Meu MacBook molhou e preciso de ajuda urgente.',
  tldr=[
   '<strong>Desligue na hora</strong> (segure o botão de energia) e não tente religar para testar.',
   'Desconecte o carregador e deixe o MacBook aberto, de cabeça para baixo, em formato de tenda.',
   'Leve ao laboratório o quanto antes: a oxidação continua mesmo com o Mac desligado.',
   'Na maioria dos casos dá para recuperar a placa e manter os dados.',
  ],
  rel=['reparo-de-placa-logica-iphone-macbook-microssoldagem', 'iphone-caiu-na-agua-o-que-fazer', 'ipad-nao-liga-falha-chip-carga-hydra'],
  faq=[
   ('Derrubei líquido no MacBook. O que faço agora?',
    'Desligue segurando o botão de energia, tire o carregador, vire o MacBook aberto de cabeça para baixo em formato de tenda e não tente religar. Quanto antes ele chegar ao laboratório, maior a chance de recuperar a placa.'),
   ('Meu MacBook molhou mas está funcionando. Preciso levar?',
    'Sim. Os resíduos do líquido continuam oxidando a placa e podem causar curto dias depois. Uma limpeza preventiva costuma sair muito mais barata que o reparo de um curto.'),
   ('Vou perder meus dados?',
    'Na maioria dos casos, não: o reparo corrige os componentes danificados e mantém a placa original. Nos Macs com Apple Silicon, o armazenamento é soldado na placa, por isso trocar a placa inteira significa perder o que não estava em backup.'),
   ('Posso enviar o MacBook pelos Correios?',
    'Pode, desde que esteja desligado e bem embalado. Fale com a gente pelo WhatsApp antes de enviar ou veja o passo a passo na página Enviar seu aparelho.'),
  ]),
}


def esc(s):
    return html.escape(s, quote=True)


def strip_ax(s):
    """Remove blocos gerados numa execução anterior."""
    return re.sub(r'<!--ax:(\w+)-->.*?<!--/ax:\1-->\n?', '', s, flags=re.S)


def slugify(t):
    import unicodedata
    t = unicodedata.normalize('NFKD', re.sub('<[^>]+>', '', t)).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:48]


def rel_html(slugs, cls):
    items = ''.join(
        f'<li><a href="/blog/{s}"><img src="../assets/img/{POSTS[s]["thumb"][:-4]}-mini.webp" alt="" width="56" height="56" loading="lazy" decoding="async" /><span>{esc(POSTS[s]["curto"])}</span><i class="fa-solid fa-chevron-right" aria-hidden="true"></i></a></li>'
        for s in slugs)
    return f'<ul class="{cls}">{items}</ul>'


def build(slug, d):
    p = os.path.join(ROOT, 'blog', slug + '.html')
    s = strip_ax(open(p, encoding='utf-8').read())

    # corpo marcado para o CSS do modelo novo
    s = s.replace('<body>', '<body class="ax">', 1) if '<body class="ax">' not in s else s

    # fonte Inter não é usada (o refine.css força Geist)
    s = re.sub(r'\s*<link href="https://fonts\.googleapis\.com/css2\?family=Inter[^>]*>', '', s)

    # H1 curto (o <title> continua com as palavras-chave)
    s, n = re.subn(r'<h1>.*?</h1>', f'<h1>{esc(d["h1"])}</h1>', s, count=1, flags=re.S)
    assert n == 1, slug

    # foto de capa: carrega primeiro (é a maior imagem da dobra) e cabe no celular
    head_end = s.index('<article')
    m = re.search(r'<img [^>]*>', s[s.index('class="article-meta"'):head_end])
    if m:
        old = m.group(0)
        new = old.replace(' loading="lazy"', '')
        if 'fetchpriority' not in new:
            new = new.replace('<img ', '<img fetchpriority="high" ', 1)
        if 'ax-hero' not in new:
            new = new.replace('<img ', '<img class="ax-hero" ', 1) if 'class=' not in new else new.replace('class="', 'class="ax-hero ', 1)
        s = s.replace(old, new, 1)

    # resposta rápida logo abaixo do título
    wa_link = WA + d['wa'].replace(' ', '%20')
    orc_attrs = f'data-orc data-orc-prob="{esc(d["prob"])}"' + (f' data-orc-dev="{d["dev"]}"' if d['dev'] else '')
    if d['tldr']:
        lis = ''.join(f'<li>{x}</li>' for x in d['tldr'])
        box = (f'<!--ax:tldr--><div class="ax-tldr"><p class="ax-tldr-t">Resposta rápida</p><ul>{lis}</ul>'
               f'<div class="ax-tldr-b"><a href="/orcamento" {orc_attrs} class="ax-btn ax-btn-y">Pedir orçamento</a>'
               f'<a href="{wa_link}" target="_blank" rel="noopener" class="ax-btn ax-btn-g"><i class="fa-brands fa-whatsapp"></i> WhatsApp</a></div></div><!--/ax:tldr-->\n')
        s = re.sub(r'(<div class="article-meta">.*?</div>\n)', lambda m: m.group(1) + '    ' + box, s, count=1, flags=re.S)

    # âncoras nos H2 do artigo + sumário recolhível
    a0, a1 = s.index('<article'), s.index('</article>')
    body = s[a0:a1]
    toc = []
    def anchor(m):
        attrs, txt = m.group(1), m.group(2)
        if 'id="' in attrs:
            hid = re.search(r'id="([^"]+)"', attrs).group(1)
            toc.append((hid, txt)); return m.group(0)
        hid = slugify(txt); toc.append((hid, txt))
        return f'<h2{attrs} id="{hid}">{txt}</h2>'
    body = re.sub(r'<h2([^>]*)>(.*?)</h2>', anchor, body, flags=re.S)
    toc_html = ''.join(f'<li><a href="#{h}">{re.sub("<[^>]+>", "", t).strip()}</a></li>' for h, t in toc)
    toc_box = f'<!--ax:toc--><details class="ax-toc"><summary>Neste artigo <span>{len(toc)} tópicos</span></summary><ol>{toc_html}<li><a href="#perguntas">Perguntas frequentes</a></li></ol></details><!--/ax:toc-->\n'
    body = re.sub(r'(<article[^>]*>\n?)', lambda m: m.group(1) + '      ' + toc_box, body, count=1)

    # fim do artigo: onde fazer o reparo + perguntas frequentes + leia também
    svcs = [d['svc']] + ([d['svc2']] if d.get('svc2') else [])
    svc_li = ''.join(f'<li><a href="{u}"><b>{esc(t)}</b><span>Serviços, modelos atendidos e perguntas frequentes</span></a></li>' for u, t in svcs)
    onde = ('<!--ax:onde--><section class="ax-onde" aria-labelledby="onde-fazer">'
            '<h2 id="onde-fazer">Onde fazer esse reparo</h2>'
            '<p><strong>Em Itaguaí (RJ):</strong> Rua Dr. Monteiro Mendes, 67, Sala 204, Centro — perto de quem vem de Seropédica, Mangaratiba, Angra dos Reis e de toda a Costa Verde. '
            '<strong>De qualquer lugar do Brasil:</strong> envie pelos Correios e acompanhe cada etapa pelo link do reparo.</p>'
            f'<ul class="ax-links">{svc_li}'
            '<li><a href="/enviar"><b>Enviar pelos Correios</b><span>Passo a passo de embalagem e endereço</span></a></li>'
            f'<li><a href="/orcamento" {orc_attrs}><b>Orçamento rápido</b><span>Leva 30 segundos; resposta no mesmo dia</span></a></li></ul>'
            '<p class="ax-fatos">Atendimento pelo WhatsApp 24 horas · Garantia de 6 meses · Pix com 5% de desconto ou até 12x no cartão · +10 mil reparos</p>'
            '</section><!--/ax:onde-->\n')
    faq_items = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in d['faq'])
    faq = f'<!--ax:faq--><section class="ax-faq"><h2 id="perguntas">Perguntas frequentes</h2>{faq_items}</section><!--/ax:faq-->\n'
    rel = f'<!--ax:rel--><section class="ax-rel"><h2 id="leia-tambem">Leia também</h2>{rel_html(d["rel"], "ax-rel-list")}</section><!--/ax:rel-->\n'
    body = body.rstrip() + '\n\n      ' + onde + '      ' + faq + '      ' + rel + '    '
    s = s[:a0] + body + s[a1:]

    # barra lateral (computador): relacionados coerentes
    s, n = re.subn(r'(<h5>Leia também</h5>).*?(\n\s*</div>\n\s*</aside>)',
                   lambda m: m.group(1) + '\n          ' + rel_html(d['rel'], 'ax-rel-list ax-rel-side') + m.group(2), s, count=1, flags=re.S)
    assert n == 1, slug + ' sidebar'

    # barra fixa no celular
    bar = (f'<!--ax:bar--><div class="ax-bar"><a href="/orcamento" {orc_attrs} class="ax-btn ax-btn-y">Pedir orçamento</a>'
           f'<a href="{wa_link}" target="_blank" rel="noopener" class="ax-btn ax-btn-g" aria-label="WhatsApp"><i class="fa-brands fa-whatsapp"></i> WhatsApp</a></div><!--/ax:bar-->\n')
    s = s.replace('  <div class="wa-wrap"', bar + '  <div class="wa-wrap"', 1)
    assert '<!--ax:bar-->' in s, slug + ' bar'

    # dados estruturados: título igual ao H1 + FAQPage
    m = re.search(r'(<script type="application/ld\+json" data-ld="pagina">)(.*?)(</script>)', s, re.S)
    data = json.loads(m.group(2))
    data = [x for x in data if x.get('@type') != 'FAQPage']
    for x in data:
        if x.get('@type') == 'BlogPosting':
            x['headline'] = d['h1']
    data.append({'@context': 'https://schema.org', '@type': 'FAQPage',
                 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in d['faq']]})
    s = s[:m.start(2)] + '\n' + json.dumps(data, ensure_ascii=False, indent=1) + '\n  ' + s[m.end(2):]

    open(p, 'w', encoding='utf-8').write(s)
    print('ok', slug, f'{len(toc)} tópicos, {len(d["faq"])} perguntas')


if __name__ == '__main__':
    for slug, d in ART.items():
        build(slug, d)


# ---------- Páginas de serviço → guias do blog ----------
GUIAS = {
 'iphone': ['iphone-caiu-na-agua-o-que-fazer', 'iphone-nao-carrega-o-que-fazer', 'troca-de-bateria-iphone-quando-trocar-e-como-funciona', 'troca-de-vidro-iphone-preserva-tela-original', 'reparo-de-placa-logica-iphone-macbook-microssoldagem'],
 'ipad': ['ipad-nao-liga-falha-chip-carga-hydra', 'reparo-de-placa-logica-iphone-macbook-microssoldagem'],
 'macbook': ['macbook-molhou-recuperacao-placa-logica', 'reparo-de-placa-logica-iphone-macbook-microssoldagem'],
 'watch': ['troca-de-vidro-apple-watch-preserva-tela-oled'],
}


def guias(pagina, slugs):
    p = os.path.join(ROOT, pagina + '.html')
    s = strip_ax(open(p, encoding='utf-8').read())
    lis = ''.join(
        f'<li><a href="/blog/{x}"><img src="assets/img/{POSTS[x]["thumb"][:-4]}-mini.webp" alt="" width="56" height="56" loading="lazy" decoding="async" /><span>{esc(POSTS[x]["curto"])}</span><i class="fa-solid fa-chevron-right" aria-hidden="true"></i></a></li>'
        for x in slugs)
    bloco = ('<!--ax:guias--><section class="dp-section dp-guias"><div class="container">'
             '<h2>Guias do laboratório</h2><p>Entenda o defeito antes de pedir o orçamento.</p>'
             f'<ul>{lis}</ul><a class="dp-guias-all" href="/blog">Ver todos os guias</a></div></section><!--/ax:guias-->\n  ')
    i = s.index('<section class="dp-cta-section">')
    s = s[:i] + bloco + s[i:]
    open(p, 'w', encoding='utf-8').write(s)
    print('ok', pagina, len(slugs), 'guias')


if __name__ == '__main__':
    for pg, sl in GUIAS.items():
        guias(pg, sl)

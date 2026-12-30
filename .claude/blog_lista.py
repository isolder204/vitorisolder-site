"""Gera a listagem do blog (blog.html) em formato de lista, agrupada por aparelho.

Substitui tudo entre <!-- FEATURED POST --> (ou <!--bl:lista-->) e <!-- FOOTER -->.
Rode da raiz do site:  python3 .claude/blog_lista.py
"""
import os, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (slug, título, resumo, imagem, minutos)
GRUPOS = [
 ('iPhone', [
  ('iphone-caiu-na-agua-o-que-fazer', 'iPhone caiu na água: o que fazer agora',
   'Os primeiros passos, o alerta de líquido no conector e por que não usar arroz.', 'blog-molhado-aberto.jpg', 8, 'Emergência'),
  ('iphone-nao-carrega-o-que-fazer', 'iPhone não carrega: cabo, conector ou placa?',
   'Testes para fazer em casa, o que cada mensagem de carga significa e o chip Hydra.', 'blog-placa-iphone-defeito.jpg', 7, None),
  ('troca-de-bateria-iphone-quando-trocar-e-como-funciona', 'Troca de bateria do iPhone: quando trocar e como funciona',
   'Saúde da bateria, sinais de troca e os planos Fix, Premium e Select.', 'blog-bateria-aberta.jpg', 9, None),
  ('troca-de-vidro-iphone-preserva-tela-original', 'Troca de vidro do iPhone sem trocar a tela',
   'Quando dá para trocar só o vidro e manter o display OLED original.', 'blog-vidro-trincado.jpg', 7, None),
 ]),
 ('iPad', [
  ('ipad-nao-liga-falha-chip-carga-hydra', 'iPad não liga nem carrega: o chip de carga Hydra',
   'Como diagnosticamos e trocamos o chip de carga por microssoldagem.', 'blog-ipad.jpg', 7, None),
 ]),
 ('MacBook', [
  ('macbook-molhou-recuperacao-placa-logica', 'MacBook molhou: como recuperamos a placa lógica',
   'O que fazer nos primeiros minutos e o protocolo de recuperação no laboratório.', 'blog-macbook.jpg', 8, 'Emergência'),
 ]),
 ('Apple Watch', [
  ('troca-de-vidro-apple-watch-preserva-tela-oled', 'Troca de vidro do Apple Watch preservando a tela original',
   'Por que trocar só o vidro é melhor que trocar o conjunto de tela.', 'blog-watch.jpg', 6, None),
 ]),
 ('Todos os aparelhos', [
  ('reparo-de-placa-logica-iphone-macbook-microssoldagem', 'Reparo de placa lógica: o que é e quando vale a pena',
   'Microssoldagem, defeitos que têm solução e o que acontece com seus dados.', 'blog-tecnico-trabalhando.jpg', 8, None),
 ]),
]

e = lambda s: html.escape(s, quote=True)


def item(slug, t, r, img, mins, tag):
    tag_html = f'<em class="bl-tag">{e(tag)}</em>' if tag else ''
    return (f'<li><a href="/blog/{slug}" class="bl-item">'
            f'<img src="assets/img/{img[:-4]}-mini.webp" alt="" width="72" height="72" loading="lazy" decoding="async" />'
            f'<span class="bl-txt">{tag_html}<b>{e(t)}</b><small>{e(r)}</small><span class="bl-min">{mins} min de leitura</span></span>'
            f'<i class="fa-solid fa-chevron-right" aria-hidden="true"></i></a></li>')


def main():
    p = os.path.join(ROOT, 'blog.html')
    s = open(p, encoding='utf-8').read()
    total = sum(len(g[1]) for g in GRUPOS)
    nav = ''.join(f'<a href="#{re.sub(r"[^a-z]+", "-", g.lower()).strip("-")}">{e(g)}</a>' for g, _ in GRUPOS)
    blocos = ''.join(
        f'<section class="bl-grupo" id="{re.sub(r"[^a-z]+", "-", g.lower()).strip("-")}"><h2>{e(g)}</h2><ul class="bl-list">{"".join(item(*x) for x in itens)}</ul></section>'
        for g, itens in GRUPOS)
    novo = (f'<!--bl:lista-->\n  <div class="container bl-wrap">\n'
            f'    <nav class="bl-nav" aria-label="Filtrar por aparelho">{nav}</nav>\n'
            f'    {blocos}\n'
            f'    <p class="bl-fim">{total} guias escritos na bancada da iSolder, em Itaguaí (RJ). Não achou o seu defeito? '
            f'<a href="/orcamento" data-orc>Descreva o problema</a> e respondemos no mesmo dia.</p>\n'
            f'  </div>\n  <!--/bl:lista-->\n\n  ')
    a = s.find('<!--bl:lista-->')
    if a < 0:
        a = s.index('<!-- FEATURED POST -->')
    b = s.index('<!-- FOOTER -->')
    s = s[:a] + novo + s[b:]
    if '<body class="bl">' not in s:
        s = s.replace('<body>', '<body class="bl">', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('ok blog.html', total, 'artigos')


main()

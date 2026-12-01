# Gera as artes (SVG) do README do perfil. Rodar de novo depois de mudar textos:  python gerar.py
# Cada arte sai em duas versões: -escuro (tema escuro do GitHub) e -claro (tema claro).
import base64, io, os
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(AQUI, "..", "site-dh")
# a cada mudança nas artes, aumente a VERSAO: o nome da pasta muda e o GitHub não mostra a versão antiga guardada em cache
VERSAO = 3
OUT = os.path.join(AQUI, "assets", f"v{VERSAO}")
os.makedirs(OUT, exist_ok=True)

FONTE = "-apple-system, BlinkMacSystemFont, 'Segoe UI Variable Display', 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
TEMAS = {
    "escuro": dict(bg="#0a0a0b", bg2="#141416", ink="#f5f5f7", ink2="#a1a1aa", ink3="#6b6b73", line="#26262a", chip="#1c1c1f", fumaca="#ffffff", logo="logo-branco.png", grad=("#ffffff", "#7a7a82")),
    "claro":  dict(bg="#f6f6f3", bg2="#ffffff", ink="#0b0b0d", ink2="#55555c", ink3="#8a8a92", line="#e4e4e0", chip="#ececea", fumaca="#000000", logo="logo.png", grad=("#0b0b0d", "#9a9aa2")),
}

def png64(caminho, lado):
    im = Image.open(caminho).convert("RGBA")
    im.thumbnail((lado, lado), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

def svg64(caminho):
    return "data:image/svg+xml;base64," + base64.b64encode(open(caminho, "rb").read()).decode()

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def salvar(nome, tema, conteudo):
    open(os.path.join(OUT, f"{nome}-{tema}.svg"), "w", encoding="utf-8").write(conteudo)

MOV = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"

# ------------------------------------------------------------------ banner
def banner(t, k):
    logo = png64(os.path.join(SITE, t["logo"]), 220)
    linha1, linha2, destaque = ["Ensinando", "pessoas"], ["a", "criarem"], "melhor."
    W, H = 1200, 440
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <filter id="b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
  <linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{t["grad"][0]}"/><stop offset="1" stop-color="{t["grad"][1]}"/></linearGradient>
  <radialGradient id="v" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="{t["bg"]}" stop-opacity="0"/><stop offset="1" stop-color="{t["bg"]}" stop-opacity=".9"/></radialGradient>
  <clipPath id="c"><rect width="{W}" height="{H}" rx="28"/></clipPath>
</defs>
<style>
  text{{font-family:{FONTE}}}
  .f1{{animation:d1 18s ease-in-out infinite alternate}} .f2{{animation:d2 22s ease-in-out infinite alternate}} .f3{{animation:d3 26s ease-in-out infinite alternate}}
  @keyframes d1{{to{{transform:translate(260px,60px)}}}} @keyframes d2{{to{{transform:translate(-220px,-50px)}}}} @keyframes d3{{to{{transform:translate(120px,-80px)}}}}
  .w{{opacity:0;animation:w .9s cubic-bezier(.22,1,.36,1) forwards}}
  @keyframes w{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
  .logo{{opacity:0;animation:w 1.1s .1s cubic-bezier(.22,1,.36,1) forwards}}
  .cur{{animation:pisca 1s steps(1) infinite}} @keyframes pisca{{50%{{opacity:0}}}}
  {MOV}
</style>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="{t["bg"]}"/>
  <g filter="url(#b)" opacity="{'.10' if k=='escuro' else '.07'}" fill="{t["fumaca"]}">
    <circle class="f1" cx="260" cy="120" r="170"/><circle class="f2" cx="980" cy="330" r="200"/><circle class="f3" cx="640" cy="40" r="130"/>
  </g>
  <rect width="{W}" height="{H}" fill="url(#v)"/>
  <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="28" fill="none" stroke="{t["line"]}"/>

  <image class="logo" href="{logo}" x="80" y="78" width="74" height="71"/>
  <text x="172" y="106" font-size="15" font-weight="600" letter-spacing="3" fill="{t["ink3"]}">DHRIBEIRO.ME</text>
  <text x="172" y="134" font-size="17" fill="{t["ink2"]}">Dhionathan Ribeiro · DH</text>

  <text y="268" font-size="76" font-weight="700" letter-spacing="-3.2" fill="{t["ink"]}">
    <tspan x="76">{"".join(f'<tspan class="w" style="animation-delay:{.25+i*.12:.2f}s">{p} </tspan>' for i,p in enumerate(linha1))}</tspan>
  </text>
  <text y="350" font-size="76" font-weight="700" letter-spacing="-3.2" fill="{t["ink"]}">
    <tspan x="76">{"".join(f'<tspan class="w" style="animation-delay:{.49+i*.12:.2f}s">{p} </tspan>' for i,p in enumerate(linha2))}<tspan class="w" style="animation-delay:.73s" fill="url(#g)">{destaque}</tspan></tspan>
  </text>

  <text x="{W-80}" y="{H-58}" text-anchor="end" font-size="15" fill="{t["ink3"]}" font-family="ui-monospace, 'SF Mono', 'Cascadia Code', Consolas, monospace">$ dh --abrir projetos<tspan class="cur" fill="{t["ink"]}">▍</tspan></text>
</g>
</svg>'''

# ------------------------------------------------------------------ botões de link
LINKS = {
    "site":      ("dhribeiro.me", '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>'),
    "instagram": ("Instagram", '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/>'),
    "youtube":   ("YouTube", '<path d="M2.5 17a24 24 0 0 1 0-10 2 2 0 0 1 1.4-1.4 50 50 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24 24 0 0 1 0 10 2 2 0 0 1-1.4 1.4 50 50 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3z"/>'),
    "spotify":   ("Spotify", '<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>'),
    "medium":    ("Medium", '<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>'),
}
def botao(rotulo, icone, t, primario=False):
    w = 58 + int(len(rotulo) * 9.6)
    fundo, cor, borda = (t["ink"], t["bg"], "none") if primario else (t["bg2"], t["ink"], t["line"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="44" viewBox="0 0 {w} 44">
<style>text{{font-family:{FONTE}}}</style>
<rect x=".5" y=".5" width="{w-1}" height="43" rx="21.5" fill="{fundo}" stroke="{borda}"/>
<g transform="translate(18 12) scale(.83)" fill="none" stroke="{cor}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" color="{cor}">{icone}</g>
<text x="46" y="27.5" font-size="15" font-weight="600" fill="{cor}">{esc(rotulo)}</text>
</svg>'''

# ------------------------------------------------------------------ cartões dos apps
APPS = [
    ("deck", "DECK", "O celular vira um Stream Deck", "Botões no celular que abrem programas, sites e atalhos no PC.", ["Android + Windows", "Kotlin", "v1.2.1"], "deck.svg"),
    ("arquivos", "DH Arquivos", "Explorador com vidro fosco", "Pastas bonitas e busca no PC inteiro com Ctrl+Shift+F.", ["Windows", "JavaScript", "v1.0.1"], "arquivos.png"),
    ("som", "DH Som", "Volume e saída de cada app", "Escolhe o volume e o fone ou caixa de cada programa.", ["Windows", "JavaScript", "v1.3.1"], "som.png"),
    ("navegador", "DH Navegador", "Limpo, rápido e sem anúncios", "Aba anônima com senha e bloqueador de anúncios.", ["Windows", "JavaScript", "v0.2.1"], "navegador.png"),
]
def cartao(app, t, k):
    """Cartão em grade de 24 px: cabeçalho (ícone, nome, selo), linha, descrição e rodapé (etiquetas + seta).
    MX/MY são margens transparentes: dão o mesmo respiro entre os cartões na horizontal e na vertical."""
    id_, nome, sub, desc, chips, ico = app
    cam = os.path.join(SITE, "estante", "icons", ico)
    img = svg64(cam) if ico.endswith(".svg") else png64(cam, 160)
    MX, MY, w, h, P = 9, 7, 440, 212, 24
    W, H = w + 2 * MX, h + 2 * MY
    X, Y = MX, MY                       # canto do cartão
    base = Y + h - P - 13               # centro da linha de baixo
    x = X + P; cx = []
    for c in chips:
        cw = 22 + int(len(c) * 7.2)
        cx.append(f'<rect x="{x}" y="{base-13}" width="{cw}" height="26" rx="13" fill="{t["chip"]}"/><text x="{x + cw/2}" y="{base+4.5}" text-anchor="middle" font-size="12" font-weight="500" fill="{t["ink2"]}">{esc(c)}</text>')
        x += cw + 6
    sw = 70                             # selo "GRÁTIS"
    sx = X + w - P - sw
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>text{{font-family:{FONTE}}} .seta{{animation:s 2.4s ease-in-out infinite}} @keyframes s{{50%{{transform:translateX(3px)}}}} {MOV}</style>
<defs><clipPath id="i"><rect x="{X+P}" y="{Y+P}" width="56" height="56" rx="14"/></clipPath>
<linearGradient id="br" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["ink"]}" stop-opacity="{'.07' if k=='escuro' else '0'}"/><stop offset=".5" stop-color="{t["ink"]}" stop-opacity="0"/></linearGradient></defs>
<rect x="{X+.5}" y="{Y+.5}" width="{w-1}" height="{h-1}" rx="22" fill="{t["bg2"]}" stroke="{t["line"]}"/>
<rect x="{X+.5}" y="{Y+.5}" width="{w-1}" height="{h-1}" rx="22" fill="url(#br)"/>
<image href="{img}" x="{X+P}" y="{Y+P}" width="56" height="56" clip-path="url(#i)"/>
<text x="{X+P+72}" y="{Y+P+24}" font-size="21" font-weight="700" letter-spacing="-.5" fill="{t["ink"]}">{esc(nome)}</text>
<text x="{X+P+72}" y="{Y+P+46}" font-size="13.5" fill="{t["ink2"]}">{esc(sub)}</text>
<rect x="{sx}" y="{Y+P+4}" width="{sw}" height="22" rx="11" fill="none" stroke="{t["line"]}"/>
<circle cx="{sx+13}" cy="{Y+P+15}" r="3" fill="{t["ink"]}"/>
<text x="{sx+22}" y="{Y+P+19}" font-size="10.5" font-weight="600" letter-spacing="1.4" fill="{t["ink2"]}">GRÁTIS</text>
<rect x="{X+P}" y="{Y+P+76}" width="{w-2*P}" height="1" fill="{t["line"]}"/>
<text x="{X+P}" y="{Y+P+108}" font-size="13.5" fill="{t["ink2"]}">{esc(desc)}</text>
{"".join(cx)}
<g class="seta"><circle cx="{X+w-P-16}" cy="{base}" r="16" fill="{t["ink"]}"/><path d="M{X+w-P-22} {base}h12M{X+w-P-15} {base-5}l5 5-5 5" fill="none" stroke="{t["bg"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>
</svg>'''

# ------------------------------------------------------------------ ferramentas
FERRAMENTAS = ["JavaScript", "Electron", "Kotlin", "Jetpack Compose", "C#", "PHP", "HTML e CSS", "Remotion", "Godot", "Git"]
def ferramentas(t):
    linhas, x, y, W = [], 0, 0, 900
    for f in FERRAMENTAS:
        w = 32 + int(len(f) * 8.4)
        if x + w > W: x, y = 0, y + 46
        linhas.append(f'<rect x="{x+.5}" y="{y+.5}" width="{w-1}" height="37" rx="18.5" fill="{t["bg2"]}" stroke="{t["line"]}"/><text x="{x + w/2}" y="{y+24}" text-anchor="middle" font-size="14" font-weight="500" fill="{t["ink"]}">{esc(f)}</text>')
        x += w + 8
    H = y + 38
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><style>text{{font-family:{FONTE}}}</style>{"".join(linhas)}</svg>'

# ------------------------------------------------------------------ rodapé
def rodape(t):
    logo = png64(os.path.join(SITE, t["logo"]), 120)
    W, H = 900, 110
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>text{{font-family:{FONTE}}} .l{{animation:l 3s ease-in-out infinite}} @keyframes l{{0%{{transform:translateX(-160px)}}100%{{transform:translateX(900px)}}}} {MOV}</style>
<defs><linearGradient id="r"><stop offset="0" stop-color="{t["ink"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["ink"]}"/><stop offset="1" stop-color="{t["ink"]}" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect y="20" width="{W}" height="1"/></clipPath></defs>
<rect y="20" width="{W}" height="1" fill="{t["line"]}"/>
<g clip-path="url(#c)"><rect class="l" y="20" width="160" height="1" fill="url(#r)"/></g>
<image href="{logo}" x="{W/2-21}" y="52" width="42" height="40" opacity=".55"/>
</svg>'''

for k, t in TEMAS.items():
    salvar("banner", k, banner(t, k))
    for nome, (rot, ic) in LINKS.items():
        salvar(f"link-{nome}", k, botao(rot, ic, t, primario=(nome == "site")))
    for app in APPS:
        salvar(f"app-{app[0]}", k, cartao(app, t, k))
    salvar("ferramentas", k, ferramentas(t))
    salvar("rodape", k, rodape(t))
print(len(os.listdir(OUT)), "artes em", OUT)
# aponta o README para a pasta nova
rd = os.path.join(AQUI, "README.md")
import re
txt = re.sub(r'assets/(v\d+/)?', f"assets/v{VERSAO}/", open(rd, encoding="utf-8").read())
open(rd, "w", encoding="utf-8").write(txt)

# Junta topo + conteúdo + rodapé em cada página (site estático, sem dependências).
# Para mudar um texto: edite o arquivo em _paginas/ e rode  python _montar.py
import os
RAIZ = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(RAIZ, "_paginas")

def topo(titulo, desc, ativo, prefixo):
    menu = [("", "Início"), ("manual/", "Manual"), ("instalacao/", "Instalação"),
            ("downloads/", "Downloads"), ("suporte/", "Suporte")]
    itens = "".join(
        f'<a href="{prefixo}{h}"{" class=\"ativo\"" if h == ativo else ""}>{n}</a>' for h, n in menu)
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#05080d">
<link rel="icon" href="{prefixo}img/icone.png">
<link rel="apple-touch-icon" href="{prefixo}img/icone.png">
<link rel="stylesheet" href="{prefixo}estilo.css">
</head>
<body>
<header class="topo">
  <div class="conteudo">
    <a class="marca" href="{prefixo}"><img src="{prefixo}img/icone.png" alt="">Ar Touch Control</a>
    <nav class="menu">{itens}</nav>
  </div>
</header>
'''

def rodape(prefixo):
    return f'''
<footer class="rodape">
  <div class="conteudo">
    <div>© Ar Touch Control - Tecnologia em movimento</div>
    <div><a href="mailto:artouchcontrol@gmail.com">artouchcontrol@gmail.com</a> ·
      <a href="https://instagram.com/artouchcontrol" target="_blank" rel="noopener">@artouchcontrol</a></div>
  </div>
</footer>
</body>
</html>
'''

PAGINAS = [
    # arquivo fonte, destino, título, descrição, menu ativo
    ("inicio.html", "index.html", "Ar Touch Control - Suspensão a ar com controle touch",
     "Central de suspensão a ar com controle touch, app para celular e multimídia e software para PC.", ""),
    ("manual.html", "manual/index.html", "Manual do usuário - Ar Touch Control",
     "Como conectar, usar e configurar a sua central Ar Touch Control.", "manual/"),
    ("instalacao.html", "instalacao/index.html", "Manual de instalação - Ar Touch Control",
     "Ligação dos fios, válvulas, relé do compressor e sensores da central Ar Touch Control.", "instalacao/"),
    ("downloads.html", "downloads/index.html", "Downloads - Ar Touch Control",
     "App, ArTouch Studio e atualizações da central Ar Touch Control.", "downloads/"),
    ("suporte.html", "suporte/index.html", "Suporte - Ar Touch Control",
     "Fale com a Ar Touch Control.", "suporte/"),
    ("404.html", "404.html", "Página não encontrada - Ar Touch Control", "", None),
]

for fonte, destino, titulo, desc, ativo in PAGINAS:
    prof = destino.count("/")
    # 404 fica na raiz mas é servida em qualquer endereço: usa caminhos absolutos
    prefixo = "/" if fonte == "404.html" else ("../" * prof or "./")
    corpo = open(os.path.join(SRC, fonte), encoding="utf-8").read().replace("{P}", prefixo)
    caminho = os.path.join(RAIZ, destino)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(topo(titulo, desc, ativo, prefixo) + corpo + rodape(prefixo))
    print("ok", destino)

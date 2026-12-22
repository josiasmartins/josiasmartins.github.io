"""Teste de fumaca contra o site e a API NO AR (usa a rede). Nao roda no CI por padrao.

    python tests/smoke_live.py            # confere o servidor
    python tests/smoke_live.py --enviar   # tambem envia UMA mensagem de teste pelo formulario

Sai com codigo 1 se algo falhar. Util apos cada deploy ou quando o PC for religado.
"""
import json
import sys
import urllib.error
import urllib.request

BASE = "https://atlas.tailbfe2de.ts.net:8443"
FALHAS = []


def req(url, metodo="GET", corpo=None, origem=None):
    h = {"User-Agent": "smoke-test"}
    if corpo is not None:
        h["Content-Type"] = "application/json"
    if origem:
        h["Origin"] = origem
    r = urllib.request.Request(url, data=json.dumps(corpo).encode() if corpo is not None else None, headers=h, method=metodo)
    try:
        with urllib.request.urlopen(r, timeout=20) as x:
            return x.status, x.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return 0, str(e)


def checa(nome, ok, detalhe=""):
    print(("OK    " if ok else "FALHA ") + nome + ("" if ok else "  -> " + str(detalhe)[:120]))
    if not ok:
        FALHAS.append(nome)


def main():
    # /saude nao e publico (o nginx so encaminha /contato para a API); a API e conferida pelos testes de /contato abaixo.
    for caminho in ("/portfolio/", "/portfolio/en/", "/portfolio/curriculo.html", "/portfolio/en/resume.html",
                    "/portfolio/sitemap.xml", "/portfolio/assets/og.png", "/portfolio/assets/site.js"):
        s, _ = req(BASE + caminho)
        checa("200 em " + caminho, s == 200, s)
    s, b = req(BASE + "/portfolio/")
    checa("canonical no endereco principal", 'rel="canonical" href="%s/portfolio/"' % BASE in b)
    checa("botao de proposta presente", 'id="fab"' in b)
    s, _ = req(BASE + "/contato", "POST", {"nome": "x"}, origem="https://josiasmartins.github.io")
    checa("API valida dados (400)", s == 400, s)
    s, _ = req(BASE + "/contato", "POST", {"nome": "x"}, origem="https://site-malicioso.com")
    checa("API bloqueia origem estranha (403)", s == 403, s)
    s, _ = req(BASE + "/contato/mensagens")
    checa("leitura de mensagens exige chave (401)", s == 401, s)
    if "--enviar" in sys.argv:
        s, b = req(BASE + "/contato", "POST", {"nome": "Teste automatico", "email": "teste@example.com", "assunto": "smoke",
                                                "mensagem": "Mensagem de teste automatico, pode ignorar."}, origem="https://josiasmartins.github.io")
        checa("envio real pelo formulario (200)", s == 200 and '"ok":true' in b, (s, b))
    print("\n%s" % ("TUDO OK" if not FALHAS else "%d falha(s): %s" % (len(FALHAS), ", ".join(FALHAS))))
    sys.exit(1 if FALHAS else 0)


main()

"""Testes automatizados do portfolio (somente biblioteca padrao do Python).

Rodar:  python -m unittest discover -s tests -v
Cobrem: geracao das paginas, SEO, links e arquivos, paridade PT/EN, projetos e
releases, formulario e contrato com a API, curriculos, manifest/sitemap/robots.
"""
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://atlas.tailbfe2de.ts.net:8443/portfolio"
PAGES = {"pt": "index.html", "en": "en/index.html"}
RESUMES = {"pt": "curriculo.html", "en": "en/resume.html"}
ALL_HTML = list(PAGES.values()) + list(RESUMES.values()) + ["404.html"]
# Campos que o formulario envia e que a API (api/src/validacao.js) le. Mude os dois juntos.
CONTRATO_API = {"nome", "email", "assunto", "mensagem", "site"}


def ler(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


class Base(unittest.TestCase):
    """unittest com mensagens curtas (nao despeja a pagina inteira quando falha)."""

    def assertIn(self, a, b, msg=None):
        if a not in b:
            self.fail(msg or "nao encontrado: %r" % (a,))

    def assertNotIn(self, a, b, msg=None):
        if a in b:
            self.fail(msg or "nao deveria existir: %r" % (a,))

    def assertRegex(self, t, rx, msg=None):
        if not re.search(rx, t):
            self.fail(msg or "padrao nao encontrado: %s" % rx)

    def assertNotRegex(self, t, rx, msg=None):
        m = re.search(rx, t)
        if m:
            self.fail((msg or "padrao proibido") + ": %r" % m.group(0))


class Pagina(HTMLParser):
    """Extrai o que os testes precisam de um HTML."""

    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.tags = []          # (tag, dict attrs)
        self.ids = []
        self.meta = {}          # name/property -> content
        self.links = []         # (rel, href, attrs)
        self.jsonld = []
        self.title = ""
        self._in_title = False
        self._in_ld = False
        self._buf = ""
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append((tag, a))
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "meta":
            k = a.get("name") or a.get("property")
            if k:
                self.meta[k] = a.get("content", "")
        if tag == "link":
            self.links.append((a.get("rel"), a.get("href"), a))
        if tag == "title":
            self._in_title = True
        if tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld, self._buf = True, ""

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._in_ld:
            self._in_ld = False
            self.jsonld.append(self._buf)

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_ld:
            self._buf += data

    def all(self, tag):
        return [a for t, a in self.tags if t == tag]


def pagina(rel):
    return Pagina(ler(rel))


def arquivo_existe(url):
    """URL local (root-absoluta) -> existe no repositorio?"""
    path = url.split("#")[0].split("?")[0]
    if path.endswith("/"):
        path += "index.html"
    return os.path.exists(os.path.join(ROOT, path.lstrip("/")))


class TestGeracao(Base):
    def test_build_gera_exatamente_o_que_esta_versionado(self):
        """As paginas commitadas devem ser identicas ao resultado de rodar build.py."""
        with tempfile.TemporaryDirectory() as tmp:
            for item in ("build.py", "assets"):
                src = os.path.join(ROOT, item)
                (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, os.path.join(tmp, item))
            os.makedirs(os.path.join(tmp, "en"))
            for f in ("curriculo.html", "en/resume.html"):
                shutil.copy(os.path.join(ROOT, f), os.path.join(tmp, f))
            r = subprocess.run([sys.executable, "build.py"], cwd=tmp, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            for rel in PAGES.values():
                with open(os.path.join(tmp, rel), encoding="utf-8") as f:
                    self.assertEqual(f.read(), ler(rel), rel + " esta desatualizado: rode python build.py")

    def test_build_e_deterministico(self):
        with tempfile.TemporaryDirectory() as tmp:
            for item in ("build.py", "assets"):
                src = os.path.join(ROOT, item)
                (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, os.path.join(tmp, item))
            os.makedirs(os.path.join(tmp, "en"))
            saidas = []
            for _ in range(2):
                subprocess.run([sys.executable, "build.py"], cwd=tmp, check=True, capture_output=True)
                saidas.append(open(os.path.join(tmp, "index.html"), encoding="utf-8").read())
            self.assertEqual(saidas[0], saidas[1])


class TestSEO(Base):
    def test_cada_pagina_tem_um_unico_h1(self):
        for rel in PAGES.values():
            self.assertEqual(len(pagina(rel).all("h1")), 1, rel)

    def test_titulo_e_descricao_com_tamanho_bom_para_buscadores(self):
        for rel in list(PAGES.values()) + list(RESUMES.values()):
            p = pagina(rel)
            self.assertTrue(10 <= len(p.title.strip()) <= 75, "%s: titulo %d" % (rel, len(p.title)))
            d = p.meta.get("description", "")
            self.assertTrue(70 <= len(d) <= 175, "%s: descricao %d" % (rel, len(d)))

    def test_idioma_declarado(self):
        self.assertEqual(pagina("index.html").all("html")[0].get("lang"), "pt-BR")
        self.assertEqual(pagina("en/index.html").all("html")[0].get("lang"), "en")

    def test_canonical_aponta_para_o_endereco_principal(self):
        esperado = {"index.html": SITE + "/", "en/index.html": SITE + "/en/"}
        for rel, url in esperado.items():
            canon = [h for r, h, _ in pagina(rel).links if r == "canonical"]
            self.assertEqual(canon, [url], rel)

    def test_hreflang_reciproco_e_x_default(self):
        for rel in PAGES.values():
            hl = {a["hreflang"]: a["href"] for r, h, a in pagina(rel).links if r == "alternate" and "hreflang" in a}
            self.assertEqual(hl.get("pt-BR"), SITE + "/", rel)
            self.assertEqual(hl.get("en"), SITE + "/en/", rel)
            self.assertEqual(hl.get("x-default"), SITE + "/", rel)

    def test_open_graph_e_twitter_completos(self):
        for rel in PAGES.values():
            m = pagina(rel).meta
            for k in ("og:title", "og:description", "og:image", "og:url", "og:type", "og:locale", "twitter:card"):
                self.assertTrue(m.get(k), "%s sem %s" % (rel, k))
            self.assertTrue(m["og:image"].startswith("https://"), "og:image precisa ser URL absoluta")
            self.assertTrue(m["og:url"].startswith(SITE), rel)

    def test_imagem_de_compartilhamento_existe_e_tem_1200x630(self):
        with open(os.path.join(ROOT, "assets/og.png"), "rb") as f:
            cab = f.read(24)
        self.assertEqual(cab[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", cab[16:24]), (1200, 630))

    def test_json_ld_valido_com_pessoa_e_cargo(self):
        for rel in PAGES.values():
            p = pagina(rel)
            self.assertGreaterEqual(len(p.jsonld), 1, rel)
            dados = [json.loads(x) for x in p.jsonld]          # falha se o JSON for invalido
            texto = json.dumps(dados)
            self.assertIn("Person", texto, rel)
            self.assertIn("Josias Martins", texto, rel)
            self.assertIn("jobTitle", texto, rel)

    def test_robots_aponta_para_o_sitemap(self):
        r = ler("robots.txt")
        self.assertIn("Sitemap: " + SITE + "/sitemap.xml", r)
        self.assertNotIn("Disallow: /\n", r + "\n")

    def test_sitemap_lista_so_paginas_que_existem(self):
        xml = ler("sitemap.xml")
        locs = re.findall(r"<loc>([^<]+)</loc>", xml)
        self.assertGreaterEqual(len(locs), 4)
        for loc in locs:
            self.assertTrue(loc.startswith(SITE), loc)
            self.assertTrue(arquivo_existe(loc[len(SITE):] or "/"), loc + " no sitemap nao existe")
        self.assertEqual(len(locs), len(set(locs)), "URLs duplicadas no sitemap")

    def test_manifest_valido_com_icones_existentes(self):
        m = json.loads(ler("manifest.webmanifest"))
        self.assertTrue(m.get("name"))
        self.assertTrue(m.get("start_url"))
        for ic in m.get("icons", []):
            self.assertTrue(arquivo_existe(ic["src"]), ic["src"])

    def test_nao_ficou_nenhum_endereco_antigo_ou_inexistente(self):
        for rel in ALL_HTML + ["sitemap.xml", "robots.txt", "manifest.webmanifest", "build.py"]:
            t = ler(rel)
            self.assertNotIn("josiasmartins.com", t.replace("josiasmartins.com.br", ""), rel + " usa dominio que nao existe")
            self.assertNotIn("github.io/josiasmartins", t, rel)


class TestLinksEArquivos(Base):
    def test_ids_unicos_em_cada_pagina(self):
        for rel in ALL_HTML:
            ids = pagina(rel).ids
            dup = {i for i in ids if ids.count(i) > 1}
            self.assertFalse(dup, "%s: ids repetidos %s" % (rel, dup))

    def test_toda_ancora_interna_aponta_para_um_id_existente(self):
        for rel in PAGES.values():
            p = pagina(rel)
            for a in p.all("a"):
                h = a.get("href", "")
                if h.startswith("#") and len(h) > 1:
                    self.assertIn(h[1:], p.ids, "%s: %s sem destino" % (rel, h))

    def test_links_e_arquivos_locais_existem(self):
        for rel in ALL_HTML:
            p = pagina(rel)
            urls = [a.get("href") for a in p.all("a")] + [a.get("src") for a in p.all("img")] + \
                   [a.get("src") for a in p.all("script")] + [h for _, h, _ in p.links]
            for u in urls:
                if u and u.startswith("/") and not u.startswith("//"):
                    self.assertTrue(arquivo_existe(u), "%s: %s nao existe" % (rel, u))

    def test_nenhum_recurso_inseguro_http(self):
        for rel in ALL_HTML:
            self.assertNotRegex(ler(rel), r'(href|src)="http://', rel)

    def test_links_externos_em_nova_aba_tem_noopener(self):
        for rel in ALL_HTML:
            for a in pagina(rel).all("a"):
                if a.get("target") == "_blank":
                    self.assertIn("noopener", a.get("rel", ""), "%s: %s" % (rel, a.get("href")))

    def test_imagens_tem_atributo_alt(self):
        for rel in ALL_HTML:
            for im in pagina(rel).all("img"):
                self.assertIn("alt", im, "%s: img sem alt: %s" % (rel, im.get("src")))

    def test_imagens_de_conteudo_carregam_de_forma_preguicosa(self):
        for rel in PAGES.values():
            for im in pagina(rel).all("img"):
                if "/shots/" in (im.get("src") or ""):
                    self.assertEqual(im.get("loading"), "lazy", im.get("src"))

    def test_arquivos_de_imagem_sao_leves(self):
        pesados = []
        for raiz, _, nomes in os.walk(os.path.join(ROOT, "assets")):
            for n in nomes:
                if n.lower().endswith((".webp", ".jpg", ".png")) and os.path.getsize(os.path.join(raiz, n)) > 400_000:
                    pesados.append(n)
        self.assertEqual(pesados, [], "imagens acima de 400 KB deixam o site lento")

    def test_javascript_tem_sintaxe_valida(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node nao instalado")
        r = subprocess.run([node, "--check", os.path.join(ROOT, "assets/site.js")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_acessibilidade_basica(self):
        for rel in PAGES.values():
            p = pagina(rel)
            self.assertTrue(any(a.get("href") == "#main" for a in p.all("a")), "falta link 'pular para o conteudo'")
            self.assertIn("main", p.ids)
            self.assertTrue(p.meta.get("viewport"), "falta viewport")
            for b in p.all("button"):
                self.assertTrue(b.get("aria-label") or b.get("type"), "botao sem nome acessivel")


class TestPtEnParidade(Base):
    def test_mesmas_secoes_nos_dois_idiomas(self):
        pt, en = pagina("index.html"), pagina("en/index.html")
        sec = lambda p: sum(1 for t, _ in p.tags if t == "section")
        self.assertEqual(sec(pt), sec(en))
        for chave in ("top", "main", "ia", "specs"):
            self.assertIn(chave, pt.ids)
            self.assertIn(chave, en.ids)

    def test_mesmos_projetos_e_mesmos_repositorios(self):
        def projetos(p):
            return [(a.get("id"), a.get("data-repo")) for a in p.all("article") if "pj" in (a.get("class") or "")]
        pt, en = projetos(pagina("index.html")), projetos(pagina("en/index.html"))
        self.assertEqual(pt, en)
        self.assertGreaterEqual(len(pt), 8)

    def test_mesma_quantidade_de_cartoes_e_imagens(self):
        pt, en = pagina("index.html"), pagina("en/index.html")
        cartoes = lambda p: sum(1 for t, a in p.tags if "feat2" in (a.get("class") or ""))
        imgs = lambda p: sorted(a.get("src") for a in p.all("img"))
        self.assertEqual(cartoes(pt), cartoes(en))
        self.assertEqual(imgs(pt), imgs(en))

    def test_botao_de_idioma_aponta_para_o_outro_idioma(self):
        pt = [a for a in pagina("index.html").all("a") if a.get("hreflang") == "en"]
        en = [a for a in pagina("en/index.html").all("a") if a.get("hreflang") == "pt-BR"]
        self.assertEqual(pt[0]["href"], "/en/")
        self.assertEqual(en[0]["href"], "/")

    def test_cada_pagina_aponta_para_o_curriculo_do_seu_idioma(self):
        self.assertIn("/curriculo.html", [a.get("href") for a in pagina("index.html").all("a")])
        self.assertIn("/en/resume.html", [a.get("href") for a in pagina("en/index.html").all("a")])


class TestProjetosEReleases(Base):
    PRIVADOS = {"dark-factory"}

    def projetos(self, rel="index.html"):
        return [a for a in pagina(rel).all("article") if "pj" in (a.get("class") or "")]

    def test_todo_projeto_publico_tem_link_de_release_e_repo_para_atualizar_versao(self):
        for rel in PAGES.values():
            html = ler(rel)
            for a in self.projetos(rel):
                if a["id"] in self.PRIVADOS:
                    self.assertNotIn("data-repo", a, "privado nao deve consultar a API do GitHub")
                    continue
                self.assertIn("data-repo", a, a["id"])
                self.assertIn("github.com/josiasmartins/%s/releases/latest" % a["data-repo"], html, a["id"])

    def test_projeto_privado_nao_expoe_link_do_repositorio(self):
        for rel in PAGES.values():
            self.assertNotIn("github.com/josiasmartins/dark-factory", ler(rel))

    def test_todo_projeto_tem_imagem_real(self):
        for rel in PAGES.values():
            html = ler(rel)
            for a in self.projetos(rel):
                bloco = html[html.index('id="%s"' % a["id"]):]
                bloco = bloco[: bloco.index("</article>")]
                self.assertRegex(bloco, r'<img[^>]+src="/assets/shots/', "%s/%s sem print real" % (rel, a["id"]))

    def test_versoes_exibidas_seguem_o_formato_semver(self):
        for rel in PAGES.values():
            for v in re.findall(r'class="ver">[^<]*<b>([^<]+)</b>', ler(rel)):
                self.assertRegex(v, r"^v\d+\.\d+\.\d+$", rel)

    def test_secao_de_ia_tem_cartoes_e_grupo_nas_tecnologias(self):
        for rel in PAGES.values():
            html = ler(rel)
            bloco = html[html.index('<section id="ia"'):]
            bloco = bloco[: bloco.index("</section>")]
            self.assertGreaterEqual(bloco.count('class="feat2"'), 5)
            self.assertIn("LLM", html)


class TestFormulario(Base):
    def form(self, rel):
        html = ler(rel)
        ini = html.index('<form')
        return html[ini: html.index("</form>") + 7]

    def test_campos_obrigatorios_e_isca_anti_robo(self):
        for rel in PAGES.values():
            f = self.form(rel)
            for campo in ("nome", "email", "assunto", "msg", "site"):
                self.assertIn('name="%s"' % campo, f, "%s sem campo %s" % (rel, campo))
            isca = re.search(r'<input[^>]*name="site"[^>]*>', f).group(0)
            self.assertIn('tabindex="-1"', isca)
            self.assertIn("autocomplete=\"off\"", isca)
            self.assertIn('class="hp"', isca)

    def test_endereco_da_api_e_https_e_termina_em_contato(self):
        for rel in PAGES.values():
            api = re.search(r'data-api="([^"]+)"', self.form(rel)).group(1)
            self.assertTrue(api.startswith("https://"), api)
            self.assertTrue(api.endswith("/contato"), api)

    def test_email_de_contato_valido(self):
        for rel in PAGES.values():
            para = re.search(r'data-to="([^"]+)"', self.form(rel)).group(1)
            self.assertRegex(para, r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

    def test_mensagens_de_status_existem_nos_dois_idiomas(self):
        for rel in PAGES.values():
            textos = re.search(r'data-t="([^"]+)"', self.form(rel)).group(1).split("|")
            self.assertEqual(len(textos), 7, rel)
            self.assertTrue(all(t.strip() for t in textos))
            self.assertIn('id="hire-sent"', self.form(rel))

    def test_contrato_com_a_api_os_campos_enviados_sao_os_que_a_api_le(self):
        js = ler("assets/site.js")
        corpo = re.search(r"body:JSON\.stringify\(\{(.*?)\}\)", js, re.S).group(1)
        enviados = set(re.findall(r"(?:^|,)\s*(\w+):", corpo))
        self.assertEqual(enviados, CONTRATO_API,
                         "formulario e API divergem: ajuste site.js e api/src/validacao.js juntos")

    def test_javascript_trata_falha_com_alternativa_de_contato(self):
        js = ler("assets/site.js")
        for trecho in ("AbortController", "fallback", "mailto:", "mail.google.com", "f.reset()"):
            self.assertIn(trecho, js, trecho)


class TestCurriculos(Base):
    def test_curriculos_tem_secoes_esperadas(self):
        esperadas = {"curriculo.html": ["Resumo", "Experiência", "Formação", "Certificações", "Habilidades", "Idiomas"],
                     "en/resume.html": ["Summary", "Experience", "Education", "Certifications", "Skills", "Languages"]}
        for rel, secoes in esperadas.items():
            html = ler(rel)
            for s in secoes:
                self.assertIn("<h2>%s</h2>" % s, html, "%s sem %s" % (rel, s))

    def test_curriculos_trazem_contato_e_competencias_de_ia(self):
        for rel in RESUMES.values():
            html = ler(rel)
            self.assertIn("josiasmartinscaitano@gmail.com", html)
            self.assertIn("github.com/josiasmartins", html)
            self.assertIn("Deep Learning", html)

    def test_pos_graduacao_nao_concluida_nao_aparece(self):
        for rel in list(RESUMES.values()) + list(PAGES.values()):
            self.assertNotRegex(ler(rel), r"(?i)p[óo]s-gradua|postgraduate|\bMBA\b|\bmaster\b(?!/detail)", rel)

    def test_curriculos_tem_canonical_no_endereco_principal(self):
        for rel in RESUMES.values():
            canon = [h for r, h, _ in pagina(rel).links if r == "canonical"]
            self.assertEqual(len(canon), 1, rel)
            self.assertTrue(canon[0].startswith(SITE), canon)


if __name__ == "__main__":
    unittest.main()

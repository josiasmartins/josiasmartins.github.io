# Josias Martins — Portfólio

Site estático (HTML/CSS/JS puro, sem dependências) em português e inglês, com currículo nos dois idiomas.

- `build.py` gera `index.html` (PT) e `en/index.html` (EN): `python build.py`
- SEO: canonical, hreflang, Open Graph, JSON-LD, sitemap e robots
- Publicado via GitHub Pages: https://atlas.tailbfe2de.ts.net:8443/portfolio

Os prints dos projetos privados são omitidos de propósito.

## Testes

```
python -m unittest discover -s tests -v     # 44 testes do site, sem dependencias, rodam no CI
python tests/smoke_live.py                  # confere o servidor no ar (use --enviar para um envio real)
```

Cobrem: build atualizado e deterministico, SEO (titulo, descricao, canonical, hreflang, Open Graph, JSON-LD,
sitemap, robots, manifest), links e arquivos locais, ancoras, acessibilidade basica, paridade PT/EN,
projetos e releases, secao de IA, formulario (campos, isca anti-robo, contrato com a API) e curriculos.

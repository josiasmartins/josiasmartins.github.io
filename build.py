# Gera index.html (PT) e en/index.html (EN). Rode: python build.py
import os
HERE=os.path.dirname(os.path.abspath(__file__))
SITE="https://atlas.tailbfe2de.ts.net:8443/portfolio"
GH="https://github.com/josiasmartins"
LI="https://www.linkedin.com/in/josiasmartins/"

L={
'pt':dict(
 lang='pt-BR',path='/',other='/en/',other_lbl='EN',other_aria='Switch to English',locale='pt_BR',
 resume='/curriculo.html',
 title='Josias Martins — Senior Full Stack Developer e Engenheiro de IA | Angular, Java, Cloud, IA',
 desc='Josias Martins Caitano, Senior Full Stack Developer e Engenheiro de IA (Deep Learning, Python), no Bradesco. Front-end (Angular), back-end (Java/Spring, Camel), cloud (Azure, AWS), Rust e Flutter. Projetos, experiência, certificações e currículo PT/EN.',
 ogdesc='Front-end, back-end, cloud, Rust e Flutter. Do portal bancário ao launcher de jogos.',
 job='Senior Full Stack Developer e Engenheiro de IA',
 skip='Pular para o conteúdo',
 nav=[('#projetos','Projetos'),('#specs','Tecnologias'),('#ia','IA'),('#experiencia','Experiência'),('#formacao','Formação'),('#github','GitHub')],
 cv='Currículo',
 role='Senior Full Stack Developer · Bradesco · São Paulo',
 tag='Do protótipo à produção: Java, Cloud e <span class="grad">IA.</span>',avail='Aberto a vagas remotas internacionais (USD)',hirebtn='Contratar',prop='Enviar proposta',cv2='English resume',cv2_href='/en/resume.html',
 lead='Mais de 5 anos construindo plataformas financeiras de ponta a ponta e aplicativos próprios em Rust e Flutter. Do conceito ao deploy.',
 cta1='Ver projetos',cta2='Baixar currículo',
 st_t='Números que importam.',st_s='Experiência real em produção e código aberto para provar.',
 stats=[('5+','anos de experiência'),('200+','repositórios públicos'),('9','apps e utilitários'),('8+','linguagens')],
 pj_e='Projetos',pj_t='Apps que eu lancei.<br>De verdade.',pj_s='Projetos pessoais relevantes, em código aberto, com documentação e testes. Onde há release publicada, você baixa a versão pronta.',
 aurora=('Rust · egui','Aurora Launcher','O launcher de jogos que parece um console.','Navegue por controle, detecte emuladores sozinho, capas automáticas. Até 8 controles ao mesmo tempo, cada um com seu perfil.','Baixar v1.4.30','Código'),
 zephyr=('Flutter · Kotlin','Zephyr Pad','Seu celular vira um controle Xbox.','Bluetooth de baixa latência. No Windows aparece como XInput, sem instalar nada no PC.'),
 ultra=('Rust · Windows','UltraMode','1 clique','Ultra desempenho no Windows. Outro clique desfaz tudo. Com comparação antes e depois.'),
 space=('Rust · Windows','SpaceLens','BLAKE3','Analisador de disco: maiores arquivos, duplicados por conteúdo e remoção segura.'),
 lumora=('Flutter · Android','Lumora','20:00 → 07:00','Filtro de luz azul com agenda automática e ajuste inteligente ao longo da noite.'),
 sdl=('Python · ViGEmBus','SDL2XInput','Converta qualquer controle em Xbox 360.','PS4, PS5, Switch Pro e genéricos viram controles virtuais, vários ao mesmo tempo.'),
 more='Saiba mais',
 ia_e='Inteligência artificial',ia_t='IA na prática.',ia_s='Do modelo ao produto: o que já construí e estudei com IA.',ia=[('LLMs em produção','No Dark Factory, um cliente de LLM com Claude, Gemini, Groq, OpenRouter e Ollama local: troca de provedor, saída em JSON validada e novas tentativas. Gera ideias, roteiros em atos e análises de mercado.'),('Imagem e voz por IA','Uma imagem gerada por IA para cada cena do vídeo, narração com voz sintética e legendas, tudo montado automaticamente com ffmpeg.'),('Deep Learning','Certificação em Deep Learning para IA com Python e C++, pela Data Science Academy (2025).'),('Dados com Databricks','Notebooks de Spark, DataFrames e Delta Lake no Databricks, e análise de dados com Pandas.'),('Desenvolvimento com IA','Uso o Claude Code para projetar, implementar e testar software, do protótipo ao release.')],sp_e='Especificações',sp_t='Tecnologias.',sp_s='O que uso no dia a dia, comprovado em projetos reais.',
 specs=[('Back-end','<b>Java 11/17</b>, <b>Spring Boot</b>, Spring Security (JWT, OAuth2), <b>Apache Camel</b>, Node.js, TypeScript, C#/.NET'),
  ('Front-end','<b>Angular</b> (10 a 16), React, arquitetura <b>micro frontend</b>, Design System, Jasmine, Jest, Karma'),
  ('Mobile','<b>Flutter/Dart</b>, React Native, Kotlin'),
  ('Cloud e DevOps','<b>Azure</b> (Kubernetes, Cosmos DB, Service Bus, Event Hubs), <b>AWS</b> (DynamoDB, IAM), Terraform, Docker, CloudFormation, Azure DevOps'),
  ('Dados','PostgreSQL, MongoDB, Redis, DynamoDB, Kafka, Databricks/Spark, Pandas'),
  ('IA','<b>Deep Learning</b> (Python, C++), <b>LLMs</b> (Claude, Gemini, Groq, Ollama), saída estruturada em JSON, imagens e voz por IA, <b>Databricks</b> e Delta Lake, Pandas, desenvolvimento assistido por IA (<b>Claude Code</b>)'),
  ('Sistemas','<b>Rust</b>, Python, PowerShell'),
  ('Qualidade','JUnit, TDD, Selenium, Cucumber/BDD, Design Patterns, Scrum, Kanban, Lean')],
 ex_e='Experiência',ex_t='Onde eu construí.',ex_s='Projetos de clientes são confidenciais; descrevo só o que é público no meu perfil profissional.',
 jobs=[('fev. 2025 — atual','Senior Full Stack Developer','Bradesco · Tempo integral · São Paulo','<p>Desenvolvimento full stack e cloud em plataformas bancárias.</p>',['Java','Azure Service Bus','Cloud']),
  ('dez. 2022 — fev. 2025','Pleno Full Stack Developer','Accenture Brasil · Híbrido','<p><b>Open Insurance (SUSEP):</b> back-end do Sistema de Seguros Aberto.</p><p><b>OTM:</b> automação do onboarding, controle financeiro e alocações.</p><p><b>Portal PJ:</b> novo portal em micro frontend, com back-end em Apache Camel.</p>',['Java 17','Camel','Spring','Cosmos DB','Redis','Angular 16','Azure Kubernetes']),
  ('jul. 2021 — dez. 2022','Front-End Developer Júnior','Accenture Brasil · São Paulo','<p>Plataformas de investimento em micro frontends: <b>Eventos Voluntários</b> (IPOs), <b>Algo+</b>, <b>Títulos Públicos</b> e <b>Privados</b>.</p>',['Angular 10/12','Jasmine','Karma','MFE'])],
 ed_e='Formação',ed_t='Estudo constante.',
 edu_h='Faculdade',edu=[('Bacharelado em Física (trancado)','Universidade de São Paulo · 2020–2025'),('Tecnólogo em Análise e Desenv. de Sistemas','Centro Universitário Senac · 2021–2023')],
 cert_h='Certificações',cert=[('Deep Learning para IA com Python e C++','Data Science Academy · 2025'),('Azure Fundamentals','Microsoft · 2022'),('AWS Cloud Practitioner','AWS · 2023 · expirada em ago. 2026'),('Formações Angular, TypeScript e JavaScript','Alura · 2022')],
 gh_e='GitHub',gh_t='Mais código.',gh_s='Estudos aplicados: APIs, mensageria, infraestrutura como código e front-end.',
 repos=[('spring_agregador_investimento','Java · Spring'),('spring_security_jwt_oauth2','Java · JWT e OAuth2'),('sso_azure_api_spring','Java · SSO com Azure AD'),('producer_kafka_spring','Java · Kafka'),('event_hubs_azure_spring','Java · Azure Event Hubs'),('spring_dynamodb_aws_gradle','Java · AWS DynamoDB'),('terraform-aws-bucket','Terraform · AWS e Azure'),('mfe-base-florest','TypeScript · micro frontends'),('camel-car-api','Java · BFF com Camel'),('angular_translate','Angular · i18n')],
 allrepos='Ver todos os 200+ repositórios',
 fin_t='Vamos construir<br>algo <span class="grad">juntos</span>?',fin_s='Aberto a conversas sobre vagas, projetos e colaborações.',fin1='Falar no LinkedIn',fin2='Ver GitHub',
 foot='HTML, CSS e JS puros. Sem dependências.',menu='Abrir menu'),
'en':dict(
 lang='en',path='/en/',other='/',other_lbl='PT',other_aria='Mudar para português',locale='en_US',
 resume='/en/resume.html',
 title='Josias Martins — Senior Full Stack Developer and AI Engineer | Angular, Java, Cloud, AI',
 desc='Josias Martins Caitano, Senior Full Stack Developer and AI Engineer (Deep Learning, Python), at Bradesco. Front-end (Angular), back-end (Java/Spring, Camel), cloud (Azure, AWS), Rust and Flutter. Projects, experience, certifications and resume EN/PT.',
 ogdesc='Front-end, back-end, cloud, Rust and Flutter. From banking portals to a game launcher.',
 job='Senior Full Stack Developer and AI Engineer',
 skip='Skip to content',
 nav=[('#projects','Projects'),('#specs','Tech'),('#ia','AI'),('#experience','Experience'),('#education','Education'),('#github','GitHub')],
 cv='Resume',
 role='Senior Full Stack Developer · Bradesco · São Paulo',
 tag='From prototype to production: Java, Cloud and <span class="grad">AI.</span>',avail='Open to international remote roles (USD)',hirebtn='Hire me',prop='Send a proposal',cv2='',cv2_href='',
 lead='5+ years building financial platforms end to end, plus my own apps in Rust and Flutter. From concept to deploy.',
 cta1='See projects',cta2='Download resume',
 st_t='Numbers that matter.',st_s='Real production experience and open source to prove it.',
 stats=[('5+','years of experience'),('200+','public repositories'),('9','apps and utilities'),('8+','languages')],
 pj_e='Projects',pj_t='Apps I shipped.<br>For real.',pj_s='Relevant personal projects, open source, documented and tested. Where a release is published, you can download the ready build.',
 aurora=('Rust · egui','Aurora Launcher','The game launcher that feels like a console.','Navigate by gamepad, auto-detect emulators, automatic cover art. Up to 8 controllers at once, each with its own profile.','Download v1.4.30','Source'),
 zephyr=('Flutter · Kotlin','Zephyr Pad','Your phone becomes an Xbox controller.','Low-latency Bluetooth. On Windows it shows up as XInput, nothing to install on the PC.'),
 ultra=('Rust · Windows','UltraMode','1 click','Ultra performance on Windows. Another click undoes everything. With before and after comparison.'),
 space=('Rust · Windows','SpaceLens','BLAKE3','Disk analyzer: biggest files, duplicates by content and safe removal.'),
 lumora=('Flutter · Android','Lumora','8 PM → 7 AM','Blue-light filter with automatic schedule and smart adjustment through the night.'),
 sdl=('Python · ViGEmBus','SDL2XInput','Turn any controller into an Xbox 360.','PS4, PS5, Switch Pro and generic pads become virtual controllers, several at once.'),
 more='Learn more',
 ia_e='Artificial intelligence',ia_t='AI in practice.',ia_s='From model to product: what I have built and studied with AI.',ia=[('LLMs in production','In Dark Factory, an LLM client for Claude, Gemini, Groq, OpenRouter and local Ollama: provider fallback, validated JSON output and retries. It generates ideas, scripts in acts and market analysis.'),('AI images and voice','One AI-generated image per video scene, synthetic voice narration and captions, all assembled automatically with ffmpeg.'),('Deep Learning','Deep Learning for AI with Python and C++ certification from Data Science Academy (2025).'),('Data with Databricks','Spark, DataFrames and Delta Lake notebooks on Databricks, and data analysis with Pandas.'),('AI-assisted development','I use Claude Code to design, implement and test software, from prototype to release.')],sp_e='Specifications',sp_t='Tech specs.',sp_s='What I use every day, proven in real projects.',
 specs=[('Back-end','<b>Java 11/17</b>, <b>Spring Boot</b>, Spring Security (JWT, OAuth2), <b>Apache Camel</b>, Node.js, TypeScript, C#/.NET'),
  ('Front-end','<b>Angular</b> (10 to 16), React, <b>micro frontend</b> architecture, Design System, Jasmine, Jest, Karma'),
  ('Mobile','<b>Flutter/Dart</b>, React Native, Kotlin'),
  ('Cloud and DevOps','<b>Azure</b> (Kubernetes, Cosmos DB, Service Bus, Event Hubs), <b>AWS</b> (DynamoDB, IAM), Terraform, Docker, CloudFormation, Azure DevOps'),
  ('Data','PostgreSQL, MongoDB, Redis, DynamoDB, Kafka, Databricks/Spark, Pandas'),
  ('AI','<b>Deep Learning</b> (Python, C++), <b>LLMs</b> (Claude, Gemini, Groq, Ollama), structured JSON output, AI images and voice, <b>Databricks</b> and Delta Lake, Pandas, AI-assisted development (<b>Claude Code</b>)'),
  ('Systems','<b>Rust</b>, Python, PowerShell'),
  ('Quality','JUnit, TDD, Selenium, Cucumber/BDD, Design Patterns, Scrum, Kanban, Lean')],
 ex_e='Experience',ex_t='Where I built.',ex_s='Client projects are confidential; I describe only what is public on my professional profile.',
 jobs=[('Feb 2025 — present','Senior Full Stack Developer','Bradesco · Full-time · São Paulo','<p>Full stack and cloud development on banking platforms.</p>',['Java','Azure Service Bus','Cloud']),
  ('Dec 2022 — Feb 2025','Mid-level Full Stack Developer','Accenture Brazil · Hybrid','<p><b>Open Insurance (SUSEP):</b> back-end for the Open Insurance system.</p><p><b>OTM:</b> onboarding automation, finance control and allocations.</p><p><b>Portal PJ:</b> new micro frontend portal, with an Apache Camel back-end.</p>',['Java 17','Camel','Spring','Cosmos DB','Redis','Angular 16','Azure Kubernetes']),
  ('Jul 2021 — Dec 2022','Junior Front-End Developer','Accenture Brazil · São Paulo','<p>Micro-frontend investment platforms: <b>Voluntary Events</b> (IPOs), <b>Algo+</b>, <b>Public</b> and <b>Private Bonds</b>.</p>',['Angular 10/12','Jasmine','Karma','MFE'])],
 ed_e='Education',ed_t='Always learning.',
 edu_h='University',edu=[('B.Sc. in Physics (on hold)','University of São Paulo · 2020–2025'),('Systems Analysis and Development','Centro Universitário Senac · 2021–2023')],
 cert_h='Certifications',cert=[('Deep Learning for AI with Python and C++','Data Science Academy · 2025'),('Azure Fundamentals','Microsoft · 2022'),('AWS Cloud Practitioner','AWS · 2023 · expired Aug 2026'),('Angular, TypeScript and JavaScript tracks','Alura · 2022')],
 gh_e='GitHub',gh_t='More code.',gh_s='Applied studies: APIs, messaging, infrastructure as code and front-end.',
 repos=[('spring_agregador_investimento','Java · Spring'),('spring_security_jwt_oauth2','Java · JWT and OAuth2'),('sso_azure_api_spring','Java · SSO with Azure AD'),('producer_kafka_spring','Java · Kafka'),('event_hubs_azure_spring','Java · Azure Event Hubs'),('spring_dynamodb_aws_gradle','Java · AWS DynamoDB'),('terraform-aws-bucket','Terraform · AWS and Azure'),('mfe-base-florest','TypeScript · micro frontends'),('camel-car-api','Java · BFF with Camel'),('angular_translate','Angular · i18n')],
 allrepos='See all 200+ repositories',
 fin_t="Let's build<br>something <span class=\"grad\">together</span>?",fin_s='Open to conversations about roles, projects and collaborations.',fin1='Message on LinkedIn',fin2='View GitHub',
 foot='Plain HTML, CSS and JS. Zero dependencies.',menu='Open menu')}

IDS={'pt':['projetos','specs','experiencia','formacao','github'],'en':['projects','specs','experience','education','github']}

CONTACT_EMAIL="josiasmartinscaitano@gmail.com"  # TROQUE pelo e-mail que vai receber as propostas

def svg_aurora():
    return """<svg viewBox="0 0 520 330" role="img" aria-label="Tela do Aurora Launcher com carrossel de capas">
<defs><linearGradient id="a1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff375f"/><stop offset="1" stop-color="#5e5ce6"/></linearGradient><linearGradient id="a2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff9f0a"/><stop offset="1" stop-color="#ff375f"/></linearGradient><linearGradient id="a3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2997ff"/><stop offset="1" stop-color="#bf5af2"/></linearGradient><linearGradient id="a4" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#30d5c8"/><stop offset="1" stop-color="#2997ff"/></linearGradient><radialGradient id="ag" cx=".5" cy="1" r=".9"><stop offset="0" stop-color="#5e5ce6" stop-opacity=".6"/><stop offset="1" stop-opacity="0"/></radialGradient></defs>
<rect x="6" y="6" width="508" height="318" rx="22" fill="#0b0b0d" stroke="#3a3a3c" stroke-width="3"/><rect x="6" y="6" width="508" height="318" rx="22" fill="url(#ag)"/>
<rect x="24" y="22" width="86" height="8" rx="4" fill="#3a3a3c"/><circle cx="486" cy="26" r="6" fill="#30d5c8"/>
<g transform="translate(40 80)"><rect width="84" height="116" rx="10" fill="url(#a1)" opacity=".5" transform="rotate(-8 42 58)"/></g>
<g transform="translate(120 70)"><rect width="96" height="132" rx="11" fill="url(#a2)" opacity=".75" transform="rotate(-4 48 66)"/></g>
<g transform="translate(206 44)"><rect width="108" height="152" rx="13" fill="url(#a3)" stroke="#fff" stroke-width="3"/><rect x="14" y="108" width="80" height="8" rx="4" fill="#fff" opacity=".6"/><rect x="14" y="124" width="50" height="6" rx="3" fill="#fff" opacity=".4"/></g>
<g transform="translate(306 70)"><rect width="96" height="132" rx="11" fill="url(#a4)" opacity=".75" transform="rotate(4 48 66)"/></g>
<g transform="translate(396 80)"><rect width="84" height="116" rx="10" fill="url(#a1)" opacity=".5" transform="rotate(8 42 58)"/></g>
<text x="260" y="238" text-anchor="middle" fill="#f5f5f7" font-family="system-ui,sans-serif" font-size="17" font-weight="700">Nome do jogo</text>
<rect x="215" y="254" width="90" height="30" rx="15" fill="#fff"/><text x="260" y="274" text-anchor="middle" fill="#000" font-family="system-ui,sans-serif" font-size="13" font-weight="800" letter-spacing="2">JOGAR</text>
<g fill="#30d5c8"><circle cx="40" cy="304" r="7"/></g><g fill="#ff375f"><circle cx="66" cy="304" r="7"/></g><g fill="#ff9f0a"><circle cx="92" cy="304" r="7"/></g></svg>"""

def svg_ultra(lbl):
    return f"""<svg viewBox="0 0 520 330" role="img" aria-label="{lbl[0]}">
<defs><linearGradient id="u1" x1="0" x2="1"><stop offset="0" stop-color="#ff9f0a"/><stop offset="1" stop-color="#ff375f"/></linearGradient><linearGradient id="u2" x1="0" x2="1"><stop offset="0" stop-color="#30d5c8"/><stop offset="1" stop-color="#2997ff"/></linearGradient></defs>
<rect x="6" y="6" width="508" height="318" rx="22" fill="#0b0b0d" stroke="#3a3a3c" stroke-width="3"/>
<g font-family="system-ui,sans-serif" font-size="14" fill="#a1a1a6">
<text x="36" y="58" font-weight="700" fill="#f5f5f7" font-size="16">{lbl[1]}</text>
<text x="36" y="92">RAM</text><rect x="100" y="78" width="370" height="16" rx="8" fill="#1d1d1f"/><rect x="100" y="78" width="320" height="16" rx="8" fill="url(#u1)"/>
<text x="36" y="122">CPU</text><rect x="100" y="108" width="370" height="16" rx="8" fill="#1d1d1f"/><rect x="100" y="108" width="260" height="16" rx="8" fill="url(#u1)"/>
<text x="36" y="152">{lbl[3]}</text><rect x="100" y="138" width="370" height="16" rx="8" fill="#1d1d1f"/><rect x="100" y="138" width="300" height="16" rx="8" fill="url(#u1)"/>
<text x="36" y="206" font-weight="700" fill="#f5f5f7" font-size="16">{lbl[2]}</text>
<text x="36" y="240">RAM</text><rect x="100" y="226" width="370" height="16" rx="8" fill="#1d1d1f"/><rect x="100" y="226" width="130" height="16" rx="8" fill="url(#u2)"/>
<text x="36" y="270">CPU</text><rect x="100" y="256" width="370" height="16" rx="8" fill="#1d1d1f"/><rect x="100" y="256" width="80" height="16" rx="8" fill="url(#u2)"/>
<text x="36" y="300">{lbl[3]}</text><rect x="100" y="286" width="370" height="16" rx="8" fill="#1d1d1f"/><rect x="100" y="286" width="110" height="16" rx="8" fill="url(#u2)"/></g>
<text x="490" y="58" text-anchor="end" font-family="system-ui,sans-serif" font-size="11" fill="#6e6e73">{lbl[4]}</text></svg>"""

def svg_space():
    return """<svg viewBox="0 0 520 330" role="img" aria-label="Mapa de uso de disco em blocos">
<rect x="6" y="6" width="508" height="318" rx="22" fill="#0b0b0d" stroke="#3a3a3c" stroke-width="3"/>
<g stroke="#0b0b0d" stroke-width="4">
<rect x="22" y="22" width="230" height="170" rx="10" fill="#2997ff"/><rect x="256" y="22" width="130" height="100" rx="10" fill="#bf5af2"/><rect x="390" y="22" width="108" height="100" rx="10" fill="#30d5c8"/>
<rect x="256" y="126" width="70" height="66" rx="10" fill="#ff9f0a"/><rect x="330" y="126" width="168" height="66" rx="10" fill="#ff375f"/>
<rect x="22" y="196" width="150" height="104" rx="10" fill="#5e5ce6"/><rect x="176" y="196" width="100" height="104" rx="10" fill="#32d74b"/><rect x="280" y="196" width="110" height="50" rx="10" fill="#64d2ff"/><rect x="280" y="250" width="110" height="50" rx="10" fill="#ffd60a"/><rect x="394" y="196" width="104" height="104" rx="10" fill="#ac8e68"/></g>
<g font-family="system-ui,sans-serif" font-weight="700" fill="#fff" font-size="15"><text x="38" y="52">Videos</text><text x="272" y="52">Jogos</text><text x="406" y="52">.iso</text><text x="38" y="226">Backups</text><text x="410" y="226">Cache</text></g></svg>"""

def svg_lumora():
    return """<svg viewBox="0 0 520 330" role="img" aria-label="Celular com filtro de luz azul ativo">
<defs><linearGradient id="l1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb340"/><stop offset="1" stop-color="#ff6b35"/></linearGradient><linearGradient id="l2" x1="0" x2="1"><stop offset="0" stop-color="#ff9f0a"/><stop offset="1" stop-color="#ff375f"/></linearGradient></defs>
<rect x="6" y="6" width="508" height="318" rx="22" fill="#0b0b0d" stroke="#3a3a3c" stroke-width="3"/>
<g transform="translate(160 -30)"><rect x="0" y="40" width="200" height="330" rx="34" fill="#111" stroke="#48484a" stroke-width="4"/><rect x="10" y="52" width="180" height="306" rx="26" fill="url(#l1)" opacity=".92"/>
<circle cx="100" cy="150" r="34" fill="#fff" opacity=".9"/><g stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".9"><path d="M100 96v-14M100 218v14M46 150h-14M168 150h14M62 112l-10-10M148 188l10 10M62 188l-10 10M148 112l10-10"/></g>
<rect x="30" y="250" width="140" height="10" rx="5" fill="#fff" opacity=".35"/><rect x="30" y="250" width="92" height="10" rx="5" fill="#fff"/><circle cx="122" cy="255" r="10" fill="#fff"/>
<rect x="30" y="288" width="140" height="10" rx="5" fill="#fff" opacity=".35"/><rect x="30" y="288" width="48" height="10" rx="5" fill="#fff"/><circle cx="78" cy="293" r="10" fill="#fff"/></g>
<g font-family="system-ui,sans-serif" font-size="13" font-weight="700" fill="#a1a1a6"><text x="36" y="70">20:00</text><text x="36" y="300">07:00</text><path d="M62 96v140" stroke="#3a3a3c" stroke-width="2" stroke-dasharray="4 6"/><circle cx="62" cy="96" r="7" fill="#ff9f0a"/><circle cx="62" cy="236" r="7" fill="#64d2ff"/></g></svg>"""

def svg_sdl():
    pad="""<path d="M-60 -22c10-22 40-26 60-26s50 4 60 26l26 62c6 16-6 30-22 24l-24-14h-80l-24 14c-16 6-28-8-22-24z" fill="{c}" stroke="#fff" stroke-opacity=".25" stroke-width="3"/>"""
    return f"""<svg viewBox="0 0 520 330" role="img" aria-label="Controles PS4, Switch e genérico convertidos em Xbox 360">
<defs><linearGradient id="s1" x1="0" x2="1"><stop offset="0" stop-color="#32d74b"/><stop offset="1" stop-color="#30d5c8"/></linearGradient></defs>
<rect x="6" y="6" width="508" height="318" rx="22" fill="#0b0b0d" stroke="#3a3a3c" stroke-width="3"/>
<g transform="translate(96 78) scale(.8)">{pad.format(c='#2c2c2e')}<circle cx="-30" cy="0" r="12" fill="#48484a"/><circle cx="30" cy="22" r="12" fill="#48484a"/></g>
<g transform="translate(96 176) scale(.8)">{pad.format(c='#3a1f2b')}<circle cx="-30" cy="0" r="12" fill="#ff375f"/><circle cx="30" cy="22" r="12" fill="#ff375f"/></g>
<g transform="translate(96 274) scale(.8)">{pad.format(c='#1f2f3a')}<circle cx="-30" cy="0" r="12" fill="#2997ff"/><circle cx="30" cy="22" r="12" fill="#2997ff"/></g>
<g stroke="url(#s1)" stroke-width="4" fill="none" stroke-linecap="round"><path d="M180 90C240 90 240 165 300 165"/><path d="M180 188C230 188 250 170 300 168"/><path d="M180 286C240 286 240 175 300 170"/></g>
<path d="M296 158l16 8-16 8z" fill="#32d74b"/>
<g transform="translate(400 170) scale(1.15)">{pad.format(c='#0e3b1d')}<circle cx="-30" cy="0" r="12" fill="#32d74b"/><circle cx="30" cy="22" r="12" fill="#32d74b"/><circle cx="0" cy="-8" r="7" fill="#fff"/></g>
<text x="400" y="292" text-anchor="middle" font-family="system-ui,sans-serif" font-size="14" font-weight="700" fill="#32d74b">Xbox 360 (XInput)</text></svg>"""

def svg_zephyr():
    return """<svg viewBox="0 0 520 330" role="img" aria-label="Celular na horizontal funcionando como controle Xbox">
<defs><linearGradient id="z1" x1="0" x2="1"><stop offset="0" stop-color="#30d5c8"/><stop offset="1" stop-color="#2997ff"/></linearGradient></defs>
<rect x="6" y="6" width="508" height="318" rx="22" fill="#0b0b0d" stroke="#3a3a3c" stroke-width="3"/>
<rect x="60" y="86" width="400" height="190" rx="34" fill="#111" stroke="#48484a" stroke-width="4"/><rect x="72" y="98" width="376" height="166" rx="24" fill="#050507"/>
<circle cx="140" cy="182" r="40" fill="none" stroke="url(#z1)" stroke-width="3" opacity=".9"/><circle cx="140" cy="182" r="17" fill="#fff" opacity=".85"/>
<g fill="#48484a"><rect x="214" y="150" width="30" height="64" rx="8"/><rect x="197" y="167" width="64" height="30" rx="8"/></g>
<g transform="translate(300 148)"><rect x="0" y="0" width="34" height="14" rx="7" fill="#48484a"/><rect x="42" y="0" width="34" height="14" rx="7" fill="#48484a"/></g>
<circle cx="392" cy="166" r="15" fill="#ffd60a"/><circle cx="364" cy="192" r="15" fill="#2997ff"/><circle cx="420" cy="192" r="15" fill="#ff375f"/><circle cx="392" cy="218" r="15" fill="#32d74b"/>
<rect x="84" y="108" width="62" height="16" rx="8" fill="#2c2c2e"/><rect x="374" y="108" width="62" height="16" rx="8" fill="#2c2c2e"/>
<g stroke="url(#z1)" stroke-width="3" fill="none" stroke-linecap="round"><path d="M260 66c-26-24-26-44 0-52" opacity=".9"/><path d="M260 56c-14-12-14-24 0-32" opacity=".6"/></g>
<text x="260" y="304" text-anchor="middle" font-family="system-ui,sans-serif" font-size="14" font-weight="700" fill="#30d5c8">Bluetooth LE → Xbox (XInput)</text></svg>"""

def svg_factory(k):
    L={'pt':['Roteiro','Voz','Imagens','Montagem','Upload','Criar vídeo','Painel'],'en':['Script','Voice','Images','Assembly','Upload','Create video','Panel']}[k]
    steps=''
    xs=[40,138,236,334,432]
    cols=['#bf5af2','#2997ff','#30d5c8','#ff9f0a','#ff375f']
    for i,(x,c) in enumerate(zip(xs,cols)):
        steps+=f'<rect x="{x}" y="196" width="80" height="80" rx="18" fill="#161617" stroke="{c}" stroke-width="3"/><text x="{x+40}" y="242" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="700" fill="#f5f5f7">{L[i]}</text><circle cx="{x+40}" cy="216" r="6" fill="{c}"/>'
        if i<4: steps+=f'<path d="M{x+84} 236h10" stroke="#6e6e73" stroke-width="3" stroke-linecap="round"/>'
    return f"""<svg viewBox="0 0 520 330" role="img" aria-label="{L[6]}: fluxo de criação de vídeo">
<rect x="6" y="6" width="508" height="318" rx="22" fill="#0b0b0d" stroke="#3a3a3c" stroke-width="3"/>
<rect x="6" y="6" width="508" height="40" rx="22" fill="#161617"/><circle cx="30" cy="26" r="6" fill="#ff5f57"/><circle cx="50" cy="26" r="6" fill="#febc2e"/><circle cx="70" cy="26" r="6" fill="#28c840"/>
<text x="260" y="31" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" fill="#86868b">Dark Factory</text>
<g font-family="system-ui,sans-serif"><rect x="40" y="68" width="440" height="96" rx="16" fill="#161617"/>
<text x="60" y="98" font-size="14" font-weight="700" fill="#f5f5f7">Canal</text><rect x="60" y="108" width="190" height="34" rx="10" fill="#0b0b0d" stroke="#3a3a3c"/><text x="74" y="130" font-size="13" fill="#86868b">▾</text>
<rect x="300" y="108" width="160" height="34" rx="17" fill="#2997ff"/><text x="380" y="130" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">▶ {L[5]}</text></g>
{steps}
<rect x="40" y="290" width="440" height="8" rx="4" fill="#1d1d1f"/><rect x="40" y="290" width="290" height="8" rx="4" fill="url(#dfp)"/>
<defs><linearGradient id="dfp" x1="0" x2="1"><stop offset="0" stop-color="#bf5af2"/><stop offset="1" stop-color="#2997ff"/></linearGradient></defs></svg>"""

PROJ={
'pt':[
 dict(id='aurora',k='Rust · egui · Windows',n='Aurora Launcher',h='O launcher de jogos que parece um console.',
  d='Você liga o computador e só aperta JOGAR. O Aurora organiza seus jogos de vários consoles em um carrossel de capas, navegável 100% pelo controle, sem mouse e sem teclado.',
  f=[('Navegue com o controle','Xbox, PlayStation e genéricos. Até 8 controles ao mesmo tempo, cada um com seu perfil de jogador.'),('Detecta os emuladores','Switch, PSP, PS2, PS3, Xbox 360, PS5 (experimental), Dolphin e outros. Um emulador por console.'),('Capas automáticas','Baixa as capas, reconhece ISOs pelo conteúdo e guarda tudo em cache. Favoritos, recentes e tempo de jogo.')],
  chips=['Rust','egui','gilrs','Windows'],ver='v1.4.50',btn='Baixar Aurora',asset='Instalador e versão portátil',svg=svg_aurora()),
 dict(id='dark-factory',k='Python · IA generativa · ffmpeg',n='Dark Factory',h='Uma fábrica de vídeos para YouTube, do roteiro ao upload.',
  d='Painel local para operar vários canais do YouTube. Você escolhe o canal e clica em Criar vídeo: o sistema faz roteiro, narração, imagens, edição e envio privado. Também compara seus canais com os melhores do nicho e aponta oportunidades.',
  f=[('Do roteiro ao vídeo pronto','A IA planeja em atos, escreve, revisa, narra com voz expressiva, gera uma imagem por cena e monta tudo com ffmpeg, com legendas grandes, capítulos e arquivo .srt.'),('Compara e diagnostica','Compara cada canal com os maiores do mesmo nicho, mede 20 nichos de oportunidade e dá nota de 0 a 100 com lista de melhorias.'),('Custo mínimo','Prioriza serviços gratuitos (Gemini, Pollinations, edge-tts e a cota gratuita da API do YouTube).')],
  chips=['Python','IA generativa','ffmpeg','YouTube API'],ver='v1.0.0',btn='Falar sobre este projeto',asset='código privado',priv=True,svg=''),
 dict(id='zephyr-pad',k='Flutter · Kotlin · Android',n='Zephyr Pad',h='Seu celular vira um controle Xbox.',
  d='Use o celular Android como controle Bluetooth de baixa latência. No Windows ele é reconhecido como um controle Xbox (XInput), sem instalar nada no PC.',
  f=[('Dois modos','Windows via Bluetooth LE (HID sobre GATT), com driver XInput nativo. Outros aparelhos via Bluetooth clássico, como gamepad HID genérico.'),('Feito para os polegares','Analógicos flutuantes, direcional de 8 direções, gatilhos analógicos sensíveis à pressão e multitoque real.'),('Vibração dos jogos','O jogo manda o comando de vibração do Xbox e o celular vibra. A fila nunca cresce: só o estado mais novo é enviado.')],
  chips=['Dart','Flutter','Kotlin','Bluetooth LE','MIT'],ver='v1.1.0',btn='Baixar APK',asset='zephyr-pad-1.1.0.apk',svg=svg_zephyr()),
 dict(id='ultramode',k='Rust · PowerShell · Windows',n='UltraMode',h='Um clique para o desempenho máximo.',
  d='Liga um modo de ultra desempenho no Windows: só o essencial fica rodando, para jogos e programas pesados aproveitarem o hardware. Outro clique devolve tudo como estava.',
  f=[('Faz o trabalho pesado','Ativa o plano Ultimate Performance, desliga cerca de 40 serviços não essenciais e fecha apps em segundo plano.'),('100% reversível','Antes de mexer, salva o estado original. Serviços críticos (rede, áudio, vídeo, Defender) nunca são tocados.'),('Antes e depois','Mostra a comparação de RAM, CPU, processos e serviços, para você ver o ganho.')],
  chips=['Rust','egui','PowerShell','CI','MIT'],ver='v1.3.0',btn='Baixar UltraMode',asset='UltraMode.exe',svg=svg_ultra(('Antes e depois do modo ultra','Antes','Depois','Serviços','ilustrativo'))),
 dict(id='spacelens',k='Rust · egui · Windows',n='SpaceLens',h='Descubra o que está lotando seu disco.',
  d='Um analisador de disco rápido, com interface escura e moderna. Em segundos mostra onde está o espaço, o que está duplicado e o que ninguém abre há anos.',
  f=[('Varredura paralela','Escaneia uma pasta ou todos os discos de uma vez, usando todos os núcleos.'),('Duplicados por conteúdo','Compara tamanho, depois amostras e o arquivo inteiro com hash BLAKE3. Nada de falso positivo.'),('Remoção segura','Arquivos vão para a Lixeira, com confirmação. Nunca apaga direto.')],
  chips=['Rust','egui','BLAKE3','Testes E2E'],ver='v0.2.0',btn='Baixar SpaceLens',asset='SpaceLens.exe',svg=svg_space()),
 dict(id='lumora',k='Flutter · Android',n='Lumora',h='Noites mais confortáveis para os olhos.',
  d='Um filtro de luz azul simples e bonito. Cobre a tela inteira com um tom âmbar, acima de qualquer app, e acompanha a noite sozinho.',
  f=[('Dois controles','Redução de luz azul e escurecimento, com ajuste ao vivo enquanto você arrasta. Cenas prontas: entardecer, leitura e madrugada.'),('Agenda inteligente','Liga e desliga sozinho, mesmo com o app fechado ou após reiniciar. A intensidade sobe e desce ao longo da noite.'),('Pausa rápida','Pelo notificação, pausa por 2 minutos para telas do sistema que não aceitam toque com overlay.')],
  chips=['Dart','Flutter','Kotlin','Android'],ver='v1.1.0',btn='Baixar APK',asset='lumora-1.1.0.apk',svg=svg_lumora()),
 dict(id='sdl2xinput',k='Python · SDL2 · ViGEmBus',n='SDL2XInput',h='Qualquer controle vira um Xbox 360.',
  d='Muitos jogos de PC só entendem controle Xbox. O SDL2XInput lê controles PS4, PS5, Switch Pro e genéricos e os apresenta ao Windows como controles Xbox 360 virtuais.',
  f=[('Vários ao mesmo tempo','Cada controle ganha seu próprio Xbox 360 virtual, com botão de conectar e desconectar.'),('Esconde o original','Com HidHide, o jogo vê só o controle virtual, sem entradas duplicadas.'),('Reconecta sozinho','Lembra dos controles usados e reconecta ao plugar. Instala o ViGEmBus se faltar.')],
  chips=['Python','SDL2','ViGEmBus','HidHide'],ver='v1.3.0',btn='Baixar SDL2XInput',asset='SDL2XInput.exe e modo terminal',svg=svg_sdl()),
 dict(id='smart-tv-remote',k='Flutter · Android · Wi-Fi e infravermelho',n='Controle TV',h='Controle remoto universal para Smart TVs.',
  d='Controla a TV pelo Wi-Fi (Samsung, LG, Roku e Sony) ou pelo infravermelho do celular (Samsung e LG), mesmo sem rede. Reconecta sozinho quando você volta ao app.',
  f=[('Wi-Fi ou infravermelho','Usa o emissor IR do celular quando não há rede, e Wi-Fi quando há, com mais recursos.'),('Atalhos e voz','Abre YouTube, Netflix e Crunchyroll, digita por voz e tem teclado numérico. Segure setas, volume e canal para repetir.'),('Reconexão automática','Guarda a autorização da TV e reconecta quando o Wi-Fi cai ou a TV liga.')],
  chips=['Dart','Flutter','Kotlin','Infravermelho','Wi-Fi'],ver='v1.0.0',btn='Baixar APK',asset='smart-tv-remote-1.0.0.apk',svg=svg_zephyr()),
 dict(id='ventilador-remote',k='Flutter · Android · Infravermelho',n='Ventilador Remote',h='Seu celular vira o controle do ventilador.',
  d='Usa o emissor infravermelho do celular para controlar o ventilador, sem Wi-Fi, Bluetooth ou nuvem. Feito para o Arno Eole Ultra Torre Neo2.',
  f=[('Descobre o seu modelo','Testa o "Ligar" de 128 modelos conhecidos, um por segundo, até o ventilador reagir. A configuração é feita uma vez só.'),('Infravermelho de verdade','Pisca o LED IR a 38 kHz com o mesmo padrão de pulsos do controle original (protocolo NEC).'),('Funciona offline','Sem internet, sem conta e sem nuvem.')],
  chips=['Dart','Flutter','Kotlin','Infravermelho','NEC'],ver='v0.1.0',btn='Baixar APK',asset='ventilador-remote-0.1.0.apk',svg=''),
],
'en':[
 dict(id='aurora',k='Rust · egui · Windows',n='Aurora Launcher',h='The game launcher that feels like a console.',
  d='You turn on the PC and just press PLAY. Aurora organizes games from many consoles in a cover carousel, fully navigable by gamepad, no mouse or keyboard needed.',
  f=[('Navigate by gamepad','Xbox, PlayStation and generic pads. Up to 8 controllers at once, each with its own player profile.'),('Detects emulators','Switch, PSP, PS2, PS3, Xbox 360, PS5 (experimental), Dolphin and more. One emulator per console.'),('Automatic cover art','Downloads covers, identifies ISOs by their contents and caches everything. Favorites, recents and play time.')],
  chips=['Rust','egui','gilrs','Windows'],ver='v1.4.50',btn='Download Aurora',asset='Installer and portable build',svg=svg_aurora()),
 dict(id='dark-factory',k='Python · Generative AI · ffmpeg',n='Dark Factory',h='A video factory for YouTube, from script to upload.',
  d='A local panel to run several YouTube channels. Pick a channel and click Create video: the system writes the script, narrates, generates images, edits and uploads privately. It also benchmarks your channels against the best in each niche and points out opportunities.',
  f=[('From script to finished video','AI plans in acts, writes, reviews, narrates with an expressive voice, generates one image per scene and assembles everything with ffmpeg, with large captions, chapters and an .srt file.'),('Benchmarks and diagnoses','Compares each channel with the biggest in the same niche, measures 20 opportunity niches and gives a 0–100 score with an action list.'),('Minimal cost','Prioritizes free services (Gemini, Pollinations, edge-tts and the free YouTube API quota).')],
  chips=['Python','Generative AI','ffmpeg','YouTube API'],ver='v1.0.0',btn='Talk about this project',asset='private code',priv=True,svg=''),
 dict(id='zephyr-pad',k='Flutter · Kotlin · Android',n='Zephyr Pad',h='Your phone becomes an Xbox controller.',
  d='Use an Android phone as a low-latency Bluetooth gamepad. On Windows it is recognized as an Xbox (XInput) controller, with nothing to install on the PC.',
  f=[('Two modes','Windows over Bluetooth LE (HID over GATT) with the native XInput driver. Other devices over classic Bluetooth, as a generic HID gamepad.'),('Built for thumbs','Floating analog sticks, 8-way d-pad, pressure-sensitive analog triggers and real multitouch.'),('Game rumble','The game sends the Xbox rumble command and the phone vibrates. The queue never grows: only the newest state is sent.')],
  chips=['Dart','Flutter','Kotlin','Bluetooth LE','MIT'],ver='v1.1.0',btn='Download APK',asset='zephyr-pad-1.1.0.apk',svg=svg_zephyr()),
 dict(id='ultramode',k='Rust · PowerShell · Windows',n='UltraMode',h='One click for maximum performance.',
  d='Switches Windows to an ultra performance mode: only essentials keep running, so games and heavy apps get the most from the hardware. Another click puts everything back.',
  f=[('Does the heavy lifting','Enables the Ultimate Performance plan, stops about 40 non-essential services and closes background apps.'),('Fully reversible','Saves the original state first. Critical services (network, audio, video, Defender) are never touched.'),('Before and after','Shows a RAM, CPU, process and service comparison so you can see the gain.')],
  chips=['Rust','egui','PowerShell','CI','MIT'],ver='v1.3.0',btn='Download UltraMode',asset='UltraMode.exe',svg=svg_ultra(('Before and after ultra mode','Before','After','Services','illustrative'))),
 dict(id='spacelens',k='Rust · egui · Windows',n='SpaceLens',h='Find out what is filling your disk.',
  d='A fast disk analyzer with a modern dark interface. In seconds it shows where the space went, what is duplicated and what nobody has opened in years.',
  f=[('Parallel scan','Scans one folder or all drives at once, using every core.'),('Duplicates by content','Compares size, then samples and the whole file with a BLAKE3 hash. No false positives.'),('Safe removal','Files go to the Recycle Bin after confirmation. Never deletes directly.')],
  chips=['Rust','egui','BLAKE3','E2E tests'],ver='v0.2.0',btn='Download SpaceLens',asset='SpaceLens.exe',svg=svg_space()),
 dict(id='lumora',k='Flutter · Android',n='Lumora',h='Nights that are easier on the eyes.',
  d='A simple, beautiful blue-light filter. It covers the whole screen with a warm amber tone, above any app, and follows the night on its own.',
  f=[('Two controls','Blue-light reduction and dimming, applied live as you drag. Ready scenes: dusk, reading and late night.'),('Smart schedule','Turns on and off by itself, even with the app closed or after a reboot. Strength rises and eases through the night.'),('Quick pause','From the notification, pause for 2 minutes for system screens that refuse touches under an overlay.')],
  chips=['Dart','Flutter','Kotlin','Android'],ver='v1.1.0',btn='Download APK',asset='lumora-1.1.0.apk',svg=svg_lumora()),
 dict(id='sdl2xinput',k='Python · SDL2 · ViGEmBus',n='SDL2XInput',h='Any controller becomes an Xbox 360.',
  d='Many PC games only understand Xbox controllers. SDL2XInput reads PS4, PS5, Switch Pro and generic pads and presents them to Windows as virtual Xbox 360 controllers.',
  f=[('Several at once','Each controller gets its own virtual Xbox 360, with a connect/disconnect button.'),('Hides the original','With HidHide, the game sees only the virtual pad, with no duplicate inputs.'),('Auto-reconnect','Remembers controllers you used and reconnects on plug-in. Installs ViGEmBus if missing.')],
  chips=['Python','SDL2','ViGEmBus','HidHide'],ver='v1.3.0',btn='Download SDL2XInput',asset='SDL2XInput.exe and terminal mode',svg=svg_sdl()),
 dict(id='smart-tv-remote',k='Flutter · Android · Wi-Fi e infravermelho',n='TV Remote',h='Universal remote for Smart TVs.',
  d='Controls the TV over Wi-Fi (Samsung, LG, Roku and Sony) or through the phone infrared (Samsung and LG), even without a network. Reconnects on its own when you return to the app.',
  f=[('Wi-Fi or infrared','Uses the phone IR blaster when there is no network, and Wi-Fi when there is, with more features.'),('Shortcuts and voice','Opens YouTube, Netflix and Crunchyroll, types by voice and has a number pad. Hold arrows, volume and channel to repeat.'),('Auto-reconnect','Remembers the TV authorization and reconnects when Wi-Fi drops or the TV turns on.')],
  chips=['Dart','Flutter','Kotlin','Infrared','Wi-Fi'],ver='v1.0.0',btn='Download APK',asset='smart-tv-remote-1.0.0.apk',svg=svg_zephyr()),
 dict(id='ventilador-remote',k='Flutter · Android · Infrared',n='Fan Remote',h='Your phone becomes the fan remote.',
  d='Uses the phone infrared emitter to control the fan, with no Wi-Fi, Bluetooth or cloud. Built for the Arno Eole Ultra Torre Neo2.',
  f=[('Finds your model','Tests "Power" from 128 known models, one per second, until the fan reacts. Set up only once.'),('Real infrared','Blinks the IR LED at 38 kHz with the same pulse pattern as the original remote (NEC protocol).'),('Works offline','No internet, no account, no cloud.')],
  chips=['Dart','Flutter','Kotlin','Infrared','NEC'],ver='v0.1.0',btn='Download APK',asset='ventilador-remote-0.1.0.apk',svg=''),
]}
TLDR={'pt': {'aurora': 'Launcher de jogos para Windows, controlado só pelo gamepad.', 'zephyr-pad': 'App Android que transforma o celular em controle Xbox via Bluetooth.', 'ultramode': 'Programa que deixa o Windows no máximo desempenho com 1 clique, e desfaz.', 'spacelens': 'Analisador de disco que acha arquivos grandes e duplicados.', 'lumora': 'App Android que reduz a luz azul da tela à noite.', 'sdl2xinput': 'Faz qualquer controle funcionar como Xbox 360 no Windows.'}, 'en': {'aurora': 'Windows game launcher, controlled by gamepad alone.', 'zephyr-pad': 'Android app that turns your phone into a Bluetooth Xbox controller.', 'ultramode': 'Puts Windows in max performance with 1 click, and undoes it.', 'spacelens': 'Disk analyzer that finds large and duplicate files.', 'lumora': 'Android app that cuts screen blue light at night.', 'sdl2xinput': 'Makes any controller work as an Xbox 360 on Windows.'}}
TLDR['pt'].update({'dark-factory':'Painel local que cria vídeos e gerencia vários canais do YouTube.','smart-tv-remote':'App Android que controla a TV pelo Wi-Fi ou pelo infravermelho.','ventilador-remote':'App Android que controla o ventilador pelo infravermelho do celular.'})
TLDR['en'].update({'dark-factory':'Local panel that creates videos and manages several YouTube channels.','smart-tv-remote':'Android app that controls the TV over Wi-Fi or infrared.','ventilador-remote':'Android app that controls the fan through the phone infrared.'})
ILU={'pt':'Ilustração','en':'Illustration'}
SUM={'pt':'Em resumo','en':'In short'}
PRIV={'pt':'Repositório privado · demonstração sob consulta','en':'Private repository · demo on request'}
REL={'pt':'Última versão','en':'Latest release'}
CT={'pt':dict(id='contratar',nav='Contratar',e='Contratar',t='Precisa de um desenvolvedor?',s='Conte o que você precisa: sistema, integração, app ou consultoria. Respondo com prazo e proposta.',
  name='Nome',email='Seu e-mail',subj='Assunto',msg='Conte sobre o projeto',opts=['Contratação (CLT/PJ)','Projeto freelance','Consultoria','Outro'],send='Enviar mensagem',note='Sua mensagem chega direto para mim. Respondo por e-mail.'),
 'en':dict(id='hire',nav='Hire me',e='Hire me',t='Need a developer?',s='Tell me what you need: a system, an integration, an app or consulting. I will reply with a timeline and proposal.',
  name='Name',email='Your email',subj='Subject',msg='Tell me about the project',opts=['Full-time role','Freelance project','Consulting','Other'],send='Send message',note='Your message comes straight to me. I reply by email.')}

def _has(path): return os.path.exists(os.path.join(HERE,path))
def render_projects(k):
    out=[]
    for i,p in enumerate(PROJ[k]):
        ico=('<img class="pj-ico" src="/assets/img/%s-icon.webp" alt="" width="56" height="56" loading="lazy">'%p['id']) if _has('assets/img/%s-icon.webp'%p['id']) else ''
        import glob
        gal=sorted(glob.glob(os.path.join(HERE,'assets','shots',p['id']+'-[0-9].webp')))
        wide=_has('assets/shots/%s-wide.webp'%p['id'])
        tall=_has('assets/shots/%s-tall.webp'%p['id'])
        if tall:
            vis='<div class="shotw tall"><img src="/assets/shots/%s-tall.webp" alt="%s" loading="lazy"></div>'%(p['id'],p['n'])
        elif wide:
            vis='<div class="shotw"><img src="/assets/shots/%s-wide.webp" alt="%s" loading="lazy"></div>'%(p['id'],p['n'])
        elif gal:
            vis='<div class="gal">'+''.join('<div class="shot"><img src="/assets/shots/%s" alt="%s" loading="lazy"></div>'%(os.path.basename(g),p['n']) for g in gal)+'</div>'
        elif _has('assets/shots/%s.webp'%p['id']):
            vis='<div class="shot"><img src="/assets/shots/%s.webp" alt="Captura de tela de %s" loading="lazy"></div>'%(p['id'],p['n'])
        else: vis=((p['svg']+'<small class="cap">%s</small>'%ILU[k]) if p['svg'] else '')
        tl='<div class="tldr"><b>%s</b> %s</div>'%(SUM[k],TLDR[k][p['id']])
        rel='%s/%s/releases/latest'%(GH,{'ultramode':'UltraMode','aurora':'aurora-launcher'}.get(p['id'],p['id']))
        repo=rel.rsplit('/releases',1)[0]
        if p.get('priv'):
            dl='<div class="dl"><a class="pill" href="#%s">%s</a><span class="lock">🔒 %s</span></div>'%(CT[k]['id'],p['btn'],PRIV[k])
            if p['ver']: dl+='<small class="ver">%s: <b>%s</b></small>'%(REL[k],p['ver'])
        else:
            dl='<div class="dl"><a class="pill" href="%s" target="_blank" rel="noopener">%s</a>%s</div>'%(rel if p['ver'] else repo,p['btn'],('<a class="lnk" href="%s" target="_blank" rel="noopener">GitHub</a>'%repo) if p['ver'] else '')
            if p['ver']: dl+='<small class="ver">%s: <b>%s</b> · %s</small>'%(REL[k],p['ver'],p['asset'])
        feats=''.join('<div class="feat2"><h4>%s</h4><p>%s</p></div>'%f for f in p['f'])
        tags=''.join('<li>%s</li>'%c for c in p['chips'])
        rel='%s/%s/releases/latest'%(GH,{'ultramode':'UltraMode','aurora':'aurora-launcher'}.get(p['id'],p['id']))
        repo=rel.rsplit('/releases',1)[0]
        dr=(' data-repo="%s"'%repo.rsplit('/',1)[1]) if (not p.get('priv') and p['ver']) else ''
        out.append(f"""<article class="pj{' rev' if i%2 else ''}" id="{p['id']}"{dr}>
  <div class="w">
    <div class="pj-grid">
      <div class="pj-txt reveal"><span class="k">{p['k']}</span><h3>{ico}{p['n']}</h3>{tl}<p class="hl">{p['h']}</p><p>{p['d']}</p><ul class="tags">{tags}</ul>
        {dl}</div>
      <div class="pj-vis reveal">{vis}</div>
    </div>
    <div class="feats reveal">{feats}</div>
  </div>
</article>""")
    return '\n'.join(out)

SENT={'pt': ('Se o seu programa de e-mail não abriu, envie direto para', 'Abrir no Gmail', 'Copiar mensagem', 'Copiado!', 'Enviando…', 'Mensagem enviada! Obrigado, respondo em breve.', 'Não consegui enviar agora. Envie direto para'), 'en': ('If your email app did not open, send it straight to', 'Open in Gmail', 'Copy message', 'Copied!', 'Sending…', 'Message sent! Thank you, I will reply soon.', 'I could not send it right now. Please email')}

def render_contact(k):
    c=CT[k]
    opts=''.join('<option>%s</option>'%o for o in c['opts'])
    return f"""<section id="{c['id']}" class="light">
  <div class="w">
    <p class="eyebrow reveal">{c['e']}</p>
    <h2 class="big reveal">{c['t']}</h2>
    <p class="sub reveal">{c['s']}</p>
    <form class="hire reveal" id="hire-form" data-to="{CONTACT_EMAIL}" data-api="https://atlas.tailbfe2de.ts.net:8443/contato" data-t="{'|'.join(SENT[k])}" novalidate>
      <label>{c['name']}<input name="nome" required autocomplete="name"></label>
      <label>{c['email']}<input name="email" type="email" required autocomplete="email"></label>
      <label class="full">{c['subj']}<select name="assunto">{opts}</select></label>
      <label class="full">{c['msg']}<textarea name="msg" rows="5" required></textarea></label>
      <input name="site" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp"><div class="full"><button class="pill" type="submit">{c['send']}</button><small>{c['note']}</small></div>
      <div class="full sent" id="hire-sent" hidden></div>
    </form>
  </div>
</section>"""

def page(k):
    d=L[k];ids=IDS[k];url=SITE+d['path']
    other_url=SITE+d['other']
    pt_url,en_url=(SITE+'/',SITE+'/en/')
    nav=''.join('<li><a href="%s">%s</a></li>'%x for x in d['nav']+[('#'+CT[k]['id'],CT[k]['nav'])])
    stats=''.join('<div><b class="grad">%s</b><span>%s</span></div>'%s for s in d['stats'])
    a=d['aurora'];z=d['zephyr'];u=d['ultra'];sp=d['space'];lu=d['lumora'];sd=d['sdl']
    def tags(*t): return '<ul class="tags">'+''.join('<li>%s</li>'%x for x in t)+'</ul>'
    ia_cards=''.join('<div class="feat2"><h4>%s</h4><p>%s</p></div>'%c for c in d['ia'])
    specs=''.join('<div class="spec"><dt>%s</dt><dd>%s</dd></div>'%s for s in d['specs'])
    jobs=''.join('<article class="job reveal"><time>%s</time><div><h3>%s</h3><div class="co">%s</div>%s%s</div></article>'%(j[0],j[1],j[2],j[3],tags(*j[4])) for j in d['jobs'])
    edu=''.join('<div class="row2"><b>%s</b><span>%s</span></div>'%e for e in d['edu'])
    cert=''.join('<div class="row2"><b>%s</b><span>%s</span></div>'%e for e in d['cert'])
    repos=''.join('<li><a href="%s/%s" target="_blank" rel="noopener">%s<small>%s</small></a></li>'%(GH,r[0],r[0],r[1]) for r in d['repos'])
    ld=('{"@context":"https://schema.org","@type":"Person","name":"Josias Martins Caitano","url":"%s","jobTitle":"%s","worksFor":{"@type":"Organization","name":"Bradesco"},'
        '"address":{"@type":"PostalAddress","addressLocality":"São Paulo","addressCountry":"BR"},"sameAs":["%s","%s"],'
        '"alumniOf":[{"@type":"CollegeOrUniversity","name":"Universidade de São Paulo"},{"@type":"CollegeOrUniversity","name":"Centro Universitário Senac"}],'
        '"knowsAbout":["Angular","Java","Spring Boot","Apache Camel","Node.js","TypeScript","Rust","Flutter","Azure","AWS","Terraform","Kafka","Micro frontends"]}')%(url,d['job'],GH,LI.rstrip('/'))
    return f'''<!DOCTYPE html>
<html lang="{d['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{d['title']}</title>
<meta name="description" content="{d['desc']}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="pt-BR" href="{pt_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{pt_url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#000000">
<meta name="author" content="Josias Martins Caitano">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Josias Martins">
<meta property="og:title" content="{d['title']}">
<meta property="og:description" content="{d['ogdesc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:locale" content="{d['locale']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preload" href="/assets/site.css" as="style">
<link rel="stylesheet" href="/assets/site.css">
<script defer src="/assets/site.js"></script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">{d['skip']}</a>
<nav class="gl" aria-label="Menu">
  <div class="w">
    <a class="brand" href="#top">Josias Martins</a>
    <ul id="links">{nav}</ul>
    <div class="nr">
      <a class="lng" href="{d['other']}" hreflang="{'en' if k=='pt' else 'pt-BR'}" aria-label="{d['other_aria']}">{d['other_lbl']}</a>
      <a class="pill sm cvp" href="{d['resume']}">{d['cv']}</a>
      <a class="pill sm hirep" href="#{CT[k]['id']}">{d['hirebtn']}</a>
      <button class="mb" id="menu" aria-label="{d['menu']}" aria-expanded="false" aria-controls="links">☰</button>
    </div>
  </div>
</nav>

<main id="main">
<header class="hero" id="top">
  <div class="w">
    <div class="portrait reveal"><span class="mono" aria-hidden="true">JM</span><img src="/assets/josias.jpg" alt="Josias Martins" width="168" height="168" fetchpriority="high" onerror="this.remove()"></div>
    <span class="role reveal">{d['role']}</span><br><span class="avail reveal"><i aria-hidden="true"></i>{d['avail']}</span>
    <h1 class="reveal">Josias <span class="grad">Martins</span></h1>
    <p class="tag reveal">{d['tag']}</p>
    <p class="lead reveal">{d['lead']}</p>
    <div class="ctas reveal"><a class="pill go" href="#{CT[k]['id']}">{d['prop']}</a><a class="lnk" href="#{ids[0]}">{d['cta1']}</a><a class="lnk" href="{d['resume']}">{d['cta2']}</a>{('<a class="lnk" href="'+d['cv2_href']+'">'+d['cv2']+'</a>') if d['cv2'] else ''}</div>
  </div>
</header>

<div class="marq" aria-hidden="true"><div><span>Angular</span><span>Java</span><span>Spring Boot</span><span>Apache Camel</span><span>Rust</span><span>Flutter</span><span>Azure</span><span>AWS</span><span>Terraform</span><span>Kafka</span><span>TypeScript</span><span>Node.js</span><span>Micro frontends</span><span>Angular</span><span>Java</span><span>Spring Boot</span><span>Apache Camel</span><span>Rust</span><span>Flutter</span><span>Azure</span><span>AWS</span><span>Terraform</span><span>Kafka</span><span>TypeScript</span><span>Node.js</span><span>Micro frontends</span></div></div>

<section class="light">
  <div class="w" style="text-align:center">
    <h2 class="big reveal" style="margin:0 auto">{d['st_t']}</h2>
    <p class="sub reveal" style="margin:18px auto 0">{d['st_s']}</p>
    <div class="stats reveal">{stats}</div>
  </div>
</section>

<section id="{ids[0]}" class="pj-head">
  <div class="w">
    <p class="eyebrow reveal">{d['pj_e']}</p>
    <h2 class="big reveal">{d['pj_t']}</h2>
    <p class="sub reveal">{d['pj_s']}</p>
  </div>
</section>
{render_projects(k)}

<section id="specs" class="light">
  <div class="w">
    <p class="eyebrow reveal">{d['sp_e']}</p>
    <h2 class="big reveal">{d['sp_t']}</h2>
    <p class="sub reveal">{d['sp_s']}</p>
    <dl class="specs reveal">{specs}</dl>
  </div>
</section>

<section id="ia">
  <div class="w">
    <p class="eyebrow reveal">{d['ia_e']}</p>
    <h2 class="big reveal">{d['ia_t']}</h2>
    <p class="sub reveal">{d['ia_s']}</p>
    <div class="feats reveal">{ia_cards}</div>
  </div>
</section>

<section id="{ids[2]}">
  <div class="w">
    <p class="eyebrow reveal">{d['ex_e']}</p>
    <h2 class="big reveal">{d['ex_t']}</h2>
    <p class="sub reveal">{d['ex_s']}</p>
    <div class="exp">{jobs}</div>
  </div>
</section>

<section id="{ids[3]}" class="light">
  <div class="w">
    <p class="eyebrow reveal">{d['ed_e']}</p>
    <h2 class="big reveal">{d['ed_t']}</h2>
    <div class="two reveal"><div><h3>{d['edu_h']}</h3>{edu}</div><div><h3>{d['cert_h']}</h3>{cert}</div></div>
  </div>
</section>

<section id="github">
  <div class="w">
    <p class="eyebrow reveal">{d['gh_e']}</p>
    <h2 class="big reveal">{d['gh_t']}</h2>
    <p class="sub reveal">{d['gh_s']}</p>
    <ul class="repos reveal">{repos}</ul>
    <p style="margin-top:34px" class="reveal"><a class="lnk" href="{GH}?tab=repositories" target="_blank" rel="noopener">{d['allrepos']}</a></p>
  </div>
</section>

{render_contact(k)}

<section class="cta-final">
  <div class="w">
    <h2 class="big reveal">{d['fin_t']}</h2>
    <p class="sub reveal" style="margin:18px auto 0">{d['fin_s']}</p>
    <div class="ctas reveal"><a class="pill" href="{LI}" target="_blank" rel="me noopener">{d['fin1']}</a><a class="pill ghost" href="{GH}" target="_blank" rel="me noopener">{d['fin2']}</a><a class="lnk" href="{d['resume']}">{d['cta2']}</a></div>
  </div>
</section>
</main>
<a class="fab" id="fab" href="#{CT[k]['id']}" hidden>{d['prop']}</a>
<footer class="f"><div class="w"><span>© <span id="year">2026</span> Josias Martins Caitano</span><span>{d['foot']}</span></div></footer>
</body>
</html>
'''
open(os.path.join(HERE,'index.html'),'w',encoding='utf-8').write(page('pt'))
os.makedirs(os.path.join(HERE,'en'),exist_ok=True)
open(os.path.join(HERE,'en','index.html'),'w',encoding='utf-8').write(page('en'))
print('ok')

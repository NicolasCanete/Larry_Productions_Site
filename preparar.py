from pathlib import Path
import shutil,re,json

source=Path(r'C:\Users\Usuario\Documents\ChatGPT\MI PC\perfil-itch')
out=Path(__file__).parent
media=out/'media'
media.mkdir(exist_ok=True)
for name in ['primula.png','primula-loop.gif','black-sun.png','junk-pilgrim.png','deer.png','atack-vista.png','atack.mp4']:
    shutil.copy2(source/'media'/name,media/name)
css=(source/'CSS-Primula-enmarcada.txt').read_text(encoding='utf-8-sig').replace('custom-jonel','custom-lp').replace('--jonel-primula-motion','--lp-motion')
css=css.replace('max-width:760px','max-width:800px').replace('aspect-ratio:16/6','aspect-ratio:16/9').replace('object-fit:cover','object-fit:contain')
css=css.replace('margin-top:-12px','margin-top:0').replace('margin:0 10px','margin:0').replace('border:3px solid #8393b7','border:1px solid #8393b7;outline:6px solid #222c47;outline-offset:-7px')
css=css.replace('font-size:clamp(2rem,5.5vw,3.65rem)','font-size:clamp(2.25rem,6vw,4rem)')
css=css.replace('font-family:"Segoe UI",system-ui,sans-serif','font-family:"Segoe UI",system-ui,sans-serif')
css=css.replace('background:var(--lp-motion) center/contain no-repeat #bdc8e6;background-blend-mode:multiply;pointer-events:none;content:""','')
css=css.replace('@media (prefers-reduced-motion:no-preference){.custom-lp-hero-art::after{position:absolute;inset:0;}}','@media (prefers-reduced-motion:reduce){.custom-lp-hero-art img{content:url(https://img.itch.zone/aW1nLzMyMDQ2OTQ3LnBuZw==/original/lUXJXo.png)}}')
css=css.replace('background:var(--jb) var(--wall,','background:linear-gradient(#10172755,#101727aa),var(--jb) var(--wall,')
# Keep the original illustration visible behind the panels, without changing the source asset.
css=css.replace('background:linear-gradient(#10172755,#101727aa),var(--jb) var(--wall,','background:var(--jb) var(--wall,')
css+='\n.custom-lp .custom-lp-caption{padding:9px 14px;background:var(--jp);color:var(--jm);font-size:.75rem;text-align:center;border-inline:1px solid var(--jl)}\n.custom-lp .custom-lp-section-note{margin:-5px 0 22px;padding:10px 14px;background:var(--jb);color:var(--jm);border-left:2px solid var(--ja)}\n.custom-lp-about{padding:clamp(22px,4vw,40px)}.custom-lp-about p{max-width:70ch;margin-top:14px}.custom-lp{padding-bottom:36px}\n'
css=re.sub(r'\s*([{};])\s*',r'\1',css).strip()
html='''<div class="custom-lp">
<div class="custom-lp-hero">
<div class="custom-lp-hero-art"><img src="https://nicolascanete.github.io/Jonel_Smis_Portfolio/video/primula-loop.gif" width="640" height="360" alt="Primula, original character animation by Jonel Smis"></div>
<p class="custom-lp-caption">Primula · Personal artwork &amp; animation by Jonel Smis</p>
<div class="custom-lp-intro">
<p class="custom-lp-studio">Independent game studio</p>
<h2 class="custom-lp-name">Larry Productions</h2>
<p class="custom-lp-role">Game development. Art. Animation.</p>
<p class="custom-lp-muted">An independent studio founded by Nicolás Cañete, known as Jonel Smis.</p>
<p class="custom-lp-actions"><a class="custom-lp-button custom-lp-primary" href="https://itch.io/c/8470638/videogames">Explore games</a><a class="custom-lp-button" href="https://nicolascanete.github.io/Jonel_Smis_Portfolio/index.html">Founder’s portfolio</a></p>
</div></div>
<div class="custom-lp-block">
<h2>Selected games &amp; collaborations</h2>
<p class="custom-lp-section-note">A selection of work by our founder, Jonel Smis, with individual project credits.</p>
<div class="custom-lp-card custom-lp-feature">
<a class="custom-lp-cover" href="https://larry-productions.itch.io/black-sun"><img src="https://img.itch.zone/aW1nLzMxOTg0MDMyLnBuZw==/315x250%23c/u2V%2BKa.png" width="315" height="250" alt="Black Sun cover"></a>
<div class="custom-lp-card-copy">
<p class="custom-lp-award"><a href="https://itch.io/jam/spooky-game-jam-26">Best Art Direction · Spooky Jam 2026</a></p>
<h3>Black Sun</h3><p>Scan the stars from a dying space station and discover what’s watching from the dark.</p>
<p class="custom-lp-meta">General direction · Jonel Smis</p>
<a class="custom-lp-button" href="https://larry-productions.itch.io/black-sun">Play Black Sun</a>
</div></div>
<div class="custom-lp-game-grid">
<div class="custom-lp-card"><a class="custom-lp-cover" href="https://larry-productions.itch.io/junk-pilgrim"><img src="https://img.itch.zone/aW1nLzMxMDQ1MDk1LnBuZw==/315x250%23c/u%2Fddl%2F.png" width="315" height="250" alt="Junk Pilgrim cover"></a>
<div class="custom-lp-card-copy"><h3><a href="https://larry-productions.itch.io/junk-pilgrim">Junk Pilgrim</a></h3><p>Carry the last survivors across a world of scrap aboard a giant mechanical spider.</p><p class="custom-lp-meta">Art &amp; development · JonelSmis and TheLagger</p></div></div>
<div class="custom-lp-card"><a class="custom-lp-cover" href="https://ristence.itch.io/deer"><img src="https://img.itch.zone/aW1nLzMwMzE4MzcwLnBuZw==/315x250%23c/7cz%2BHc.png" width="315" height="250" alt="Deer cover"></a>
<div class="custom-lp-card-copy"><h3><a href="https://ristence.itch.io/deer">Deer</a></h3><p>Keep your momentum and escape wolves and hunters.</p><p class="custom-lp-meta">Design, animation &amp; art · Jonel Smis<br>Collaboration with Ristence · Published by Ristence</p></div></div>
</div></div>
<div class="custom-lp-block custom-lp-card custom-lp-about"><h2>About Larry Productions</h2><p>Larry Productions is an independent game studio founded by Nicolás Cañete (Jonel Smis), a game developer, 2D artist, animator and art director.</p><p>The work shown here brings together his experience in game development, art direction and animation, including collaborations credited above.</p></div>
<div class="custom-lp-block"><h2>Art in motion</h2><div class="custom-lp-card custom-lp-skills">
<div class="custom-lp-card-copy"><h3>Atack</h3><p>A pixel-art combat animation showcase by Jonel Smis.</p><a class="custom-lp-button" href="https://nicolascanete.github.io/Jonel_Smis_Portfolio/video/atack.mp4">Watch animation ↗</a></div>
<a class="custom-lp-demo" href="https://nicolascanete.github.io/Jonel_Smis_Portfolio/video/atack.mp4"><img src="https://nicolascanete.github.io/Jonel_Smis_Portfolio/video/atack-vista.png" width="640" height="360" alt="Watch Atack, a pixel-art combat animation demo"></a>
</div></div></div>'''
assert len(css)<=5120,len(css)
assert len(html)<=5000,len(html)
(out/'CSS-Larry-Productions.txt').write_text(css,encoding='utf-8')
(out/'HTML-Larry-Productions.txt').write_text(html,encoding='utf-8')
(out/'perfil.css').write_text(css,encoding='utf-8')
assets={
'https://img.itch.zone/aW1nLzMyMDQ2OTQ3LnBuZw==/original/lUXJXo.png':'media/primula.png',
'https://img.itch.zone/aW1nLzMxOTg0MDMyLnBuZw==/315x250%23c/u2V%2BKa.png':'media/black-sun.png',
'https://img.itch.zone/aW1nLzMxMDQ1MDk1LnBuZw==/315x250%23c/u%2Fddl%2F.png':'media/junk-pilgrim.png',
'https://img.itch.zone/aW1nLzMwMzE4MzcwLnBuZw==/315x250%23c/7cz%2BHc.png':'media/deer.png',
'https://nicolascanete.github.io/Jonel_Smis_Portfolio/video/atack-vista.png':'media/atack-vista.png',
'https://nicolascanete.github.io/Jonel_Smis_Portfolio/video/atack.mp4':'media/atack.mp4'}
local=html
for url,file in assets.items(): local=local.replace(url,file)
# Actual local cover dimensions; never stretch or crop the game artwork.
local=local.replace('src="media/deer.png" width="315" height="250"','src="media/deer.png" width="362" height="216"')
shell='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Larry Productions · Local preview</title><link rel="stylesheet" href="perfil.css"><style>body{margin:0;background:#101727}#wrapper.user_page_wrap{min-height:100vh;--wall:url(media/primula.png);--lp-motion:url(media/primula-loop.gif)}.preview-note{margin:0;padding:10px 18px;text-align:center;background:#101727;color:#c6cee5;font:12px/1.5 system-ui}.preview-note a{color:inherit} .preview-footer{padding:24px;color:#c6cee5;text-align:center;font:14px system-ui}</style></head><body><p class="preview-note">LOCAL PREVIEW · Nothing published · <a href="?motion=off">Reduced motion preview</a> · <a href="?">Animation on</a></p><div id="wrapper" class="user_page_wrap"><div class="user_page"><header id="profile_header"><div class="inner_column text_header"><h1>Larry Productions</h1></div></header><main class="inner_column profile_content"><div class="user_profile formatted">CONTENT</div></main><footer class="preview-footer">Larry Productions · Preview of custom profile content</footer></div></div><script>if(new URLSearchParams(location.search).get('motion')==='off'){const s=document.createElement('style');s.textContent='.custom-lp-hero-art::after{content:none!important}';document.head.append(s)}</script></body></html>'''
(out/'vista-previa.html').write_text(shell.replace('CONTENT',local),encoding='utf-8')
(out/'vista-previa-publica.html').write_text(shell.replace('CONTENT',html).replace('--wall:url(media/primula.png);--lp-motion:url(media/primula-loop.gif)',''),encoding='utf-8')
print(json.dumps({'css_characters':len(css),'html_characters':len(html),'output':str(out)},ensure_ascii=False))

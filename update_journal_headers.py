import re

# We need to copy the header and nav CSS into article.css
css_additions = """
    .brandrow { min-height:112px; display:grid; grid-template-columns:1fr auto 1fr; align-items:center; }
    .brand-note { max-width:210px; font-size:12px; line-height:1.35; } .brand-note.right { justify-self:end; text-align:right; }
    nav { height:49px; display:flex; align-items:center; gap:28px; border-top:1px solid var(--line); font-family:"Playfair Display",serif; font-weight:700; font-size:16px; margin-bottom: 20px;}
    nav .menu { font:20px/1 sans-serif; margin-right:5px; } nav .enquire { margin-left:auto; background:var(--rose); color:#fff; padding:10px 14px; font:600 11px "DM Sans",sans-serif; letter-spacing:.08em; text-transform:uppercase; }
    @media(max-width:800px) { .brand-note,nav a:not(.enquire):not(.menu){display:none}.brandrow{min-height:78px;grid-template-columns:1fr} }
"""

with open('article.css', 'r', encoding='utf-8') as f:
    css_content = f.read()
if 'brandrow' not in css_content:
    with open('article.css', 'a', encoding='utf-8') as f:
        f.write(css_additions)

header_html = """<header><div class="wrap"><div class="brandrow"><p class="brand-note">Curating India’s everyday rituals for the world.</p><a class="logo" href="index.html">GOLDBEES<span>Exports &amp; Imports</span></a><p class="brand-note right">Responsible sourcing.<br>Beautifully delivered.</p></div><nav><a class="menu" href="#">☰</a><a href="about.html">About</a><a href="collections.html">What we do</a><a href="why.html">Why Goldbees</a><a href="journal.html">Trade Journal</a><a href="contact.html">Contact</a><a class="enquire" href="contact.html">Buyer enquiry</a></nav></div></header>"""

for file in ['journal.html', 'article.html']:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace the old header with the new one
    content = re.sub(r'<header class="wrap brand">.*?</header>', header_html, content, flags=re.DOTALL)
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

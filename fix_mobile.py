import glob
import re

old_media_main = '@media(max-width:800px) { .wrap{width:min(100% - 28px,1280px)} .top-left span:not(:first-child),.brand-note,nav a:not(.enquire):not(.menu){display:none}.brandrow{min-height:78px;grid-template-columns:1fr}.logo{font-size:37px}.hero-grid,.journal,.contact,.faq,.about{grid-template-columns:1fr}.lead,.stories{border-right:0;padding:0 0 20px;margin-bottom:20px;border-bottom:1px solid var(--line)}.stories,.side{padding-left:0}.lead-img{height:245px}.category-grid,.export-grid{grid-template-columns:1fr}.card,.card:first-child,.export-grid article,.export-grid article:first-child{padding:0 0 24px;margin-bottom:20px;border-right:0;border-bottom:1px solid var(--line)}.proof,.route-grid,.buyer-types{grid-template-columns:1fr 1fr;gap:20px}.proof div{border:0;padding:0}.journal-list{border:0;padding:20px 0 0}.contact-copy{padding:30px}.contact-form{padding:28px}.top .wrap{height:32px} }'
new_media_main = '@media(max-width:800px) { .wrap{width:min(100% - 28px,1280px)} .top-left span:not(:first-child),.top-right span,.brand-note,nav a:not(.enquire):not(.menu){display:none}.brandrow{min-height:78px;grid-template-columns:1fr;gap:15px;padding:12px 0;text-align:center}.logo{font-size:32px}.hero-grid,.journal,.contact,.faq,.about{grid-template-columns:1fr}.lead,.stories{border-right:0;padding:0 0 20px;margin-bottom:20px;border-bottom:1px solid var(--line)}.stories,.side{padding-left:0}.lead-img{height:245px}.category-grid,.export-grid{grid-template-columns:1fr}.card,.card:first-child,.export-grid article,.export-grid article:first-child{padding:0 0 24px;margin-bottom:20px;border-right:0;border-bottom:1px solid var(--line)}.proof,.route-grid,.buyer-types{grid-template-columns:1fr;gap:20px}.proof div{border:0;padding:0}.journal-list{border:0;padding:20px 0 0}.contact-copy{padding:30px}.contact-form{padding:28px}.top .wrap{height:32px} footer .wrap { flex-direction: column !important; justify-content: center !important; gap: 12px !important; text-align: center; padding-bottom: 15px; } }'

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as fh:
        c = fh.read()
    if old_media_main in c:
        c = c.replace(old_media_main, new_media_main)
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(c)
        print('Updated mobile css in:', f)

# Add footer css to article.css
with open('article.css', 'r', encoding='utf-8') as fh:
    c = fh.read()

old_article_media = '@media(max-width:800px) { .brand-note,nav a:not(.enquire):not(.menu){display:none}.brandrow{min-height:78px;grid-template-columns:1fr} }'
new_article_media = '@media(max-width:800px) { .brand-note,nav a:not(.enquire):not(.menu){display:none}.brandrow{min-height:78px;grid-template-columns:1fr;gap:15px;padding:12px 0;text-align:center} footer .wrap { flex-direction: column !important; justify-content: center !important; gap: 12px !important; text-align: center; padding-bottom: 15px; } }'
footer_css = 'footer { margin-top:auto; background:#f0ead8; border-top:1px solid var(--line); padding:14px 0; display:flex; justify-content:space-between; align-items:center; font-size:11px; color:#7a7268; letter-spacing:.01em; } footer strong { color:var(--ink); font-weight:600; } footer a { color:#7a7268; text-decoration:none; } footer a:hover { color:var(--ink); }'

if old_article_media in c:
    c = c.replace(old_article_media, footer_css + '\n    ' + new_article_media)
    with open('article.css', 'w', encoding='utf-8') as fh:
        fh.write(c)
    print('Updated mobile css in article.css')

# Append footer to pages that don't have it
footer_html = '<footer><div class="wrap" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px"><span><strong>GOLDBEES</strong> — Exports &amp; Imports</span><span style="display:flex;gap:20px"><a href="about.html">About</a><a href="collections.html">What we do</a><a href="contact.html">Contact</a></span><span>© 2026 Goldbees</span></div></footer>'
for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as fh:
        c = fh.read()
    if '<footer>' not in c:
        c = c.replace('</body>', footer_html + '\n</body>')
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(c)
        print('Added footer html to:', f)

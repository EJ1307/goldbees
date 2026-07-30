files = ['about.html', 'contact.html', 'collections.html', 'why.html']

old_css = 'footer { padding:30px 0 38px; display:flex; justify-content:space-between; font-size:12px; color:#5b584e; } footer strong { color:var(--ink); }'
new_css = 'footer { background:#f0ead8; border-top:1px solid var(--line); padding:14px 0; display:flex; justify-content:space-between; align-items:center; font-size:11px; color:#7a7268; letter-spacing:.01em; } footer strong { color:var(--ink); font-weight:600; } footer a { color:#7a7268; text-decoration:none; } footer a:hover { color:var(--ink); }'

old_html = '<footer class="wrap"><span><strong>GOLDBEES</strong> \u2014 Indian lifestyle, exported beautifully.</span><span>\u00a9 2026 Goldbees Exports &amp; Imports</span></footer>'
new_html = '<footer><div class="wrap" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px"><span><strong>GOLDBEES</strong> \u2014 Exports &amp; Imports</span><span style="display:flex;gap:20px"><a href="about.html">About</a><a href="collections.html">What we do</a><a href="contact.html">Contact</a></span><span>\u00a9 2026 Goldbees</span></div></footer>'

for f in files:
    with open(f, 'r', encoding='utf-8') as fh:
        c = fh.read()
    c = c.replace(old_css, new_css)
    c = c.replace(old_html, new_html)
    with open(f, 'w', encoding='utf-8') as fh:
        fh.write(c)
    print('Updated:', f)

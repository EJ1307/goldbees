import glob

old_footer = 'footer { background:#f0ead8; border-top:1px solid var(--line); padding:14px 0; display:flex; justify-content:space-between; align-items:center; font-size:11px; color:#7a7268; letter-spacing:.01em; }'
new_footer = 'footer { margin-top:auto; background:#f0ead8; border-top:1px solid var(--line); padding:14px 0; display:flex; justify-content:space-between; align-items:center; font-size:11px; color:#7a7268; letter-spacing:.01em; }'

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as fh:
        c = fh.read()
    if old_footer in c:
        c = c.replace(old_footer, new_footer)
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(c)
        print('Updated footer in:', f)

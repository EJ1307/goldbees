import glob

old_nav = 'nav { height:49px; display:flex; align-items:center; gap:28px; border-top:1px solid var(--line); font-family:"Libertinus Math",serif; font-weight:700; font-size:16px; }'
new_nav = 'nav { height:49px; display:flex; align-items:center; gap:22px; border-top:1px solid var(--line); font-family:"Libertinus Math",serif; font-weight:400; font-size:15px; }'

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as fh:
        c = fh.read()
    if old_nav in c:
        c = c.replace(old_nav, new_nav)
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(c)
        print('Updated:', f)

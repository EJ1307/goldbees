import glob

old_body = 'body { margin:0; background:var(--paper); color:var(--ink); font-family:"DM Sans",sans-serif; }'
new_body = 'body { margin:0; background:var(--paper); color:var(--ink); font-family:"DM Sans",sans-serif; min-height:100vh; display:flex; flex-direction:column; }'

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as fh:
        c = fh.read()
    if old_body in c:
        c = c.replace(old_body, new_body)
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(c)
        print('Updated body in:', f)

# Also update article.css body if it has it differently
with open('article.css', 'r', encoding='utf-8') as fh:
    c = fh.read()

old_article_body = "body{margin:0;background:var(--paper);color:var(--ink);font-family:'DM Sans',sans-serif}"
new_article_body = "body{margin:0;background:var(--paper);color:var(--ink);font-family:'DM Sans',sans-serif;min-height:100vh;display:flex;flex-direction:column}"

if old_article_body in c:
    c = c.replace(old_article_body, new_article_body)
    with open('article.css', 'w', encoding='utf-8') as fh:
        fh.write(c)
    print('Updated body in: article.css')

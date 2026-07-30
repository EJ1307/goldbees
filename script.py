import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Update nav and logo in the base content
content = content.replace('<a class="logo" href="#top">', '<a class="logo" href="index.html">')
nav_old = '<nav><a class="menu" href="#">☰</a><a href="#about">About</a><a href="#collections">What we do</a><a href="#why">Why Goldbees</a><a href="#journal">Trade Journal</a><a href="#contact">Contact</a><a class="enquire" href="#contact">Buyer enquiry</a></nav>'
nav_new = '<nav><a class="menu" href="#">☰</a><a href="about.html">About</a><a href="collections.html">What we do</a><a href="why.html">Why Goldbees</a><a href="journal.html">Trade Journal</a><a href="contact.html">Contact</a><a class="enquire" href="contact.html">Buyer enquiry</a></nav>'
content = content.replace(nav_old, nav_new)

# Save updated index.html
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

# Extract top and bottom parts
head_part, rest = content.split('<main id="top" class="wrap">')
main_part, tail_part = rest.split('</main>')

# Extract sections using regex
def extract_section(section_str, full_content):
    match = re.search(r'(<section[^>]*' + section_str + r'[^>]*>.*?</section>)', full_content, re.DOTALL)
    if not match:
        match = re.search(r'(<section[^>]*>.*?<div class="section-title"><h2>' + section_str + r'.*?</section>)', full_content, re.DOTALL)
    return match.group(1) if match else ''

about_section = extract_section('class="about"', content)
collections_section = extract_section('id="collections"', content)
more_than_section = extract_section('More than a catalogue', content)
why_section = extract_section('class="why"', content)
buyer_band_section = extract_section('class="buyer-band"', content)
route_section = extract_section('class="route"', content)
faq_section = extract_section('class="faq"', content)
contact_section = extract_section('class="contact"', content)

def write_page(filename, sections, title):
    page_content = head_part.replace('<title>Goldbees — Indian Lifestyle, Exported Beautifully</title>', f'<title>{title} | Goldbees</title>')
    page_content += '<main id="top" class="wrap">\n    '
    page_content += '\n    '.join(sections)
    page_content += '\n  </main>' + tail_part
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(page_content)

write_page('about.html', [about_section], 'About')
write_page('collections.html', [collections_section, more_than_section], 'What we do')
write_page('why.html', [why_section, buyer_band_section, route_section], 'Why Goldbees')
write_page('contact.html', [faq_section, contact_section], 'Contact')

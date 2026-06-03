import os

html_dir = 'html'

for filename in os.listdir(html_dir):
    if not filename.endswith('.html'):
        continue
    filepath = os.path.join(html_dir, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace \\' with '
    content = content.replace(r"{% static \'", "{% static '")
    content = content.replace(r"\' %}", "' %}")
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
print('Fix done!')

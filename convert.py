import os
import re

html_dir = 'html'

for filename in os.listdir(html_dir):
    if not filename.endswith('.html'):
        continue
    filepath = os.path.join(html_dir, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Add load static if not there
    if '{% load static %}' not in content:
        content = '{% load static %}\n' + content

    # Replace <link href="something.css"> with <link href="{% static 'something.css' %}">
    # Only if it does not contain http or {% 
    content = re.sub(r'(<link[^>]+href=[\"\'])(?!http|{#)(?!\{%)(.*?)([\"\'])', r'\1{% static \'\2\' %}\3', content)

    # Replace <script src="something.js">
    content = re.sub(r'(<script[^>]+src=[\"\'])(?!http|{#)(?!\{%)(.*?)([\"\'])', r'\1{% static \'\2\' %}\3', content)

    # Replace <img src="images/...">
    content = re.sub(r'(<img[^>]+src=[\"\'])(?!http|{#)(?!\{%)(.*?)([\"\'])', r'\1{% static \'\2\' %}\3', content)
    
    # Replace <video ... poster="images/...">
    content = re.sub(r'(poster=[\"\'])(?!http|{#)(?!\{%)(.*?)([\"\'])', r'\1{% static \'\2\' %}\3', content)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
print('Conversion done!')

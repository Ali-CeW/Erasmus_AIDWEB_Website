import os
import re

html_dir = 'html'

for filename in os.listdir(html_dir):
    if filename.endswith('.html') and filename != 'tool.html':
        filepath = os.path.join(html_dir, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        def replacer(match):
            tool_name = match.group(1)
            tool_name = tool_name.strip('/')
            return f'href="/tool.html?resimad={tool_name}&tutorial_link=https://www.youtube.com/results?search_query={tool_name}+tutorial"'
            
        new_content = re.sub(r'href="/tool/([^/]+)/?"', replacer, content)
        
        if content != new_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated {filename}")

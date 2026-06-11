import re
import os

def remove_comments_from_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.split('\n')
    cleaned_lines = []
    in_multiline_string = False
    string_char = None
    
    for line in lines:
        stripped = line.lstrip()
        
        if not stripped or stripped.startswith('#'):
            continue
        
        if in_multiline_string:
            if string_char in line:
                in_multiline_string = False
                string_char = None
            cleaned_lines.append(line)
            continue
        
        if '"""' in line or "'''" in line:
            if line.count('"""') == 2 or line.count("'''") == 2:
                continue
            else:
                in_multiline_string = True
                string_char = '"""' if '"""' in line else "'''"
                if line.strip().startswith('"""') or line.strip().startswith("'''"):
                    continue
                else:
                    cleaned_lines.append(line.split('"""')[0].split("'''")[0].rstrip())
                    continue
        
        if '#' in line:
            in_string = False
            quote_char = None
            result = ''
            i = 0
            while i < len(line):
                char = line[i]
                if char in ['"', "'"] and (i == 0 or line[i-1] != '\\'):
                    if not in_string:
                        in_string = True
                        quote_char = char
                    elif char == quote_char:
                        in_string = False
                        quote_char = None
                    result += char
                elif char == '#' and not in_string:
                    break
                else:
                    result += char
                i += 1
            line = result.rstrip()
        
        if line.strip():
            cleaned_lines.append(line)
    
    return '\n'.join(cleaned_lines)

files = ['student.py', 'main.py', 'attedence.py', 'face_recognition.py', 'train.py', 'developer.py', 'help.py', 'check_connection.py']

for filename in files:
    if os.path.exists(filename):
        print(f"Processing {filename}...")
        cleaned_content = remove_comments_from_file(filename)
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(cleaned_content)
        print(f"Completed {filename}")


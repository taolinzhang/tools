import re

def remove_duplicate_bibtex(bib_path):
    with open(bib_path, 'r', encoding='utf-8') as f:
        content = f.read()

    entries = re.split(r'\n(?=@)', content)
    
    unique_entries = {}
    cleaned_entries = []
    
    for entry in entries:
        if not entry.strip(): continue
        
        match = re.match(r'@\w+\{([^,]+),', entry)
        if match:
            cite_key = match.group(1).strip()
            if cite_key not in unique_entries:
                unique_entries[cite_key] = True
                cleaned_entries.append(entry)
        else:
            cleaned_entries.append(entry)
            
    with open(bib_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(cleaned_entries))
        
if __name__ == "__main__":
    remove_duplicate_bibtex('ref/refs.bib')

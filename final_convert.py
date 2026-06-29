#!/usr/bin/env python3
"""
Dissertatsiyani footnote formatiga o'giradi.
FOYDALANILGAN ADABIYOTLAR bo'limidagi manbalarni
to'g'ridan-to'g'ri footnote izohlariga aylantiradi.
"""
import re

def extract_refs_from_content(content):
    """FOYDALANILGAN ADABIYOTLAR bo'limidan manbalarni ajratadi"""
    refs = {}
    
    # Find the references section
    ref_start = content.find('## FOYDALANILGAN ADABIYOTLAR')
    if ref_start == -1:
        ref_start = content.find('FOYDALANILGAN ADABIYOTLAR')
    if ref_start == -1:
        return refs
    
    # Find end of references (ILOVALAR or end)
    ref_end = content.find('## ILOVALAR', ref_start)
    if ref_end == -1:
        ref_end = content.find('### Ilova', ref_start)
    if ref_end == -1:
        ref_end = len(content)
    
    ref_section = content[ref_start:ref_end]
    lines = ref_section.split('\n')
    
    current_num = 0
    for line in lines:
        line = line.strip()
        # Match lines starting with number followed by dot
        m = re.match(r'^(\d+)\.\s+(.+)$', line)
        if m:
            num = int(m.group(1))
            text = m.group(2).strip()
            refs[num] = text
            current_num = num
    
    return refs


def main():
    with open('/projects/sandbox/informatika/dissertatsiya.md', 'r',
              encoding='utf-8') as f:
        content = f.read()
    
    # Extract references from the document itself
    refs = extract_refs_from_content(content)
    print(f"Adabiyotlar bo'limidan {len(refs)} ta manba topildi")
    
    # For refs not found in text, provide generic reference
    for i in range(1, 240):
        if i not in refs:
            refs[i] = f"Qarang: Foydalanilgan adabiyotlar ro'yxati, manba №{i}."
    
    # Find all ref patterns and collect used numbers
    pattern = r'\[(\d+(?:\s*;\s*\d+)*)\]'
    all_refs_used = set()
    for match in re.finditer(pattern, content):
        nums = [int(x.strip()) for x in match.group(1).split(';')]
        all_refs_used.update(nums)
    
    print(f"Matnda {len(all_refs_used)} ta snoska ishlatilgan")
    
    # Replace [1; 2; 3] with [^1][^2][^3]
    def replace_refs(match):
        nums = [int(x.strip()) for x in match.group(1).split(';')]
        return ''.join([f'[^{n}]' for n in nums])
    
    new_content = re.sub(pattern, replace_refs, content)
    
    # Remove the old FOYDALANILGAN ADABIYOTLAR section
    ref_start_pos = new_content.find('## FOYDALANILGAN ADABIYOTLAR')
    if ref_start_pos == -1:
        ref_start_pos = new_content.find('FOYDALANILGAN ADABIYOTLAR')
    
    ilova_pos = new_content.find('### Ilova 1', ref_start_pos) if ref_start_pos != -1 else -1
    if ilova_pos == -1:
        ilova_pos = new_content.find('## ILOVALAR', ref_start_pos) if ref_start_pos != -1 else -1
    
    if ref_start_pos != -1 and ilova_pos != -1:
        new_content = (new_content[:ref_start_pos] + 
                      "\n\n---\n\n## ILOVALAR\n\n" + 
                      new_content[ilova_pos:])
    
    # Remove duplicate ## ILOVALAR if any
    new_content = new_content.replace('## ILOVALAR\n\n## ILOVALAR', '## ILOVALAR')
    new_content = new_content.replace('## ILOVALAR\n\n### Ilova', '## ILOVALAR\n\n### Ilova')
    
    # Add footnote definitions at the very end
    footnotes = "\n\n---\n\n<!-- SNOSKALAR (Word'da sahifa pastida ko'rinadi) -->\n\n"
    for num in sorted(all_refs_used):
        ref_text = refs.get(num, f"Manba №{num}")
        footnotes += f"[^{num}]: {ref_text}\n\n"
    
    new_content += footnotes
    
    # Save
    output = '/projects/sandbox/informatika/dissertatsiya_footnotes.md'
    with open(output, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"\nFayl saqlandi: {output}")
    print(f"Fayl hajmi: {len(new_content)} belgi")
    print(f"\n{'='*60}")
    print("WORD'GA O'GIRISH YO'LLARI:")
    print('='*60)
    print("\n1. Pandoc (eng yaxshi variant):")
    print("   pandoc dissertatsiya_footnotes.md -o dissertatsiya.docx")
    print("   --reference-doc=template.docx")
    print("\n2. Onlayn konvertorlar:")
    print("   - https://pandoc.org/try/")
    print("   - https://cloudconvert.com/md-to-docx")
    print("\n3. VS Code extension: 'Markdown All in One'")
    print("\nWord'da ochilganda har bir snoska sahifa pastida")
    print("avtomatik ravishda footnote (izoh) sifatida ko'rinadi.")
    print(f"\nNamuna: Matnda [^1] ko'rinadi,")
    print(f"sahifa pastida: ¹ {refs.get(1, 'N/A')}")


if __name__ == '__main__':
    main()

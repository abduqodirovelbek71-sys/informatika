#!/usr/bin/env python3
"""
PhD Dissertatsiyasini DOCX formatida yaratish.
Times New Roman 14pt, footnote snoskalar bilan.
python-docx kutubxonasi mavjud emasligi sababli,
DOCX faylni qo'lda (zipfile + XML) yaratamiz.
"""
import zipfile
import re
import os
from xml.sax.saxutils import escape

# DOCX namespace constants
W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
CT_NS = 'http://schemas.openxmlformats.org/package/2006/content-types'
WR_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
MC_NS = 'http://schemas.openxmlformats.org/markup-compatibility/2006'



def get_content_types():
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/word/footnotes.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml"/>
  <Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
</Types>'''



def get_rels():
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>'''


def get_document_rels():
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes" Target="footnotes.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>
</Relationships>'''



def get_settings():
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
            xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:defaultTabStop w:val="708"/>
  <w:characterSpacingControl w:val="doNotCompress"/>
</w:settings>'''



def get_styles():
    """Times New Roman 14pt styles"""
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
          xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:docDefaults>
    <w:rPrDefault>
      <w:rPr>
        <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>
        <w:sz w:val="28"/>
        <w:szCs w:val="28"/>
        <w:lang w:val="uz-Latn-UZ" w:eastAsia="en-US" w:bidi="ar-SA"/>
      </w:rPr>
    </w:rPrDefault>
    <w:pPrDefault>
      <w:pPr>
        <w:spacing w:after="0" w:line="360" w:lineRule="auto"/>
        <w:jc w:val="both"/>
      </w:pPr>
    </w:pPrDefault>
  </w:docDefaults>
  <w:style w:type="paragraph" w:default="1" w:styleId="Normal">
    <w:name w:val="Normal"/>
    <w:rPr>
      <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>
      <w:sz w:val="28"/>
      <w:szCs w:val="28"/>
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading1">
    <w:name w:val="heading 1"/>
    <w:basedOn w:val="Normal"/>
    <w:next w:val="Normal"/>
    <w:pPr>
      <w:keepNext/>
      <w:spacing w:before="240" w:after="120"/>
      <w:jc w:val="center"/>
    </w:pPr>
    <w:rPr>
      <w:b/>
      <w:bCs/>
      <w:sz w:val="28"/>
      <w:szCs w:val="28"/>
      <w:caps/>
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading2">
    <w:name w:val="heading 2"/>
    <w:basedOn w:val="Normal"/>
    <w:next w:val="Normal"/>
    <w:pPr>
      <w:keepNext/>
      <w:spacing w:before="200" w:after="100"/>
      <w:jc w:val="center"/>
    </w:pPr>
    <w:rPr>
      <w:b/>
      <w:bCs/>
      <w:sz w:val="28"/>
      <w:szCs w:val="28"/>
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading3">
    <w:name w:val="heading 3"/>
    <w:basedOn w:val="Normal"/>
    <w:next w:val="Normal"/>
    <w:pPr>
      <w:keepNext/>
      <w:spacing w:before="160" w:after="80"/>
    </w:pPr>
    <w:rPr>
      <w:b/>
      <w:bCs/>
      <w:sz w:val="28"/>
      <w:szCs w:val="28"/>
    </w:rPr>
  </w:style>
  <w:style w:type="character" w:styleId="FootnoteReference">
    <w:name w:val="footnote reference"/>
    <w:rPr>
      <w:vertAlign w:val="superscript"/>
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="FootnoteText">
    <w:name w:val="footnote text"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr>
      <w:spacing w:after="0" w:line="240" w:lineRule="auto"/>
    </w:pPr>
    <w:rPr>
      <w:sz w:val="20"/>
      <w:szCs w:val="20"/>
    </w:rPr>
  </w:style>
</w:styles>'''



def extract_refs_from_content(content):
    """FOYDALANILGAN ADABIYOTLAR bo'limidan manbalarni ajratadi"""
    refs = {}
    ref_start = content.find('## FOYDALANILGAN ADABIYOTLAR')
    if ref_start == -1:
        ref_start = content.find('FOYDALANILGAN ADABIYOTLAR')
    if ref_start == -1:
        return refs
    ref_end = content.find('## ILOVALAR', ref_start)
    if ref_end == -1:
        ref_end = content.find('### Ilova', ref_start)
    if ref_end == -1:
        ref_end = len(content)
    ref_section = content[ref_start:ref_end]
    for line in ref_section.split('\n'):
        line = line.strip()
        m = re.match(r'^(\d+)\.\s+(.+)$', line)
        if m:
            refs[int(m.group(1))] = m.group(2).strip()
    return refs



def make_footnote_ref_xml(fn_id):
    """Matn ichidagi footnote reference (superscript raqam)"""
    return (f'<w:r><w:rPr><w:rStyle w:val="FootnoteReference"/></w:rPr>'
            f'<w:footnoteReference w:id="{fn_id}"/></w:r>')


def make_run(text, bold=False, italic=False):
    """Oddiy matn run yaratadi"""
    rpr = ''
    if bold or italic:
        rpr = '<w:rPr>'
        if bold:
            rpr += '<w:b/><w:bCs/>'
        if italic:
            rpr += '<w:i/><w:iCs/>'
        rpr += '</w:rPr>'
    return f'<w:r>{rpr}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'



def parse_inline(text, footnote_map, footnote_counter):
    """Parse inline markdown (bold, italic, footnote refs) and return runs XML + updated counter"""
    runs = ''
    # Process text segment by segment
    # Pattern: **bold**, *italic*, [num; num; ...]
    # We'll handle footnote refs [1; 2; 3] and bold/italic
    
    # First handle footnote references
    parts = re.split(r'\[(\d+(?:\s*;\s*\d+)*)\]', text)
    
    processed_parts = []
    for i, part in enumerate(parts):
        if i % 2 == 1:
            # This is a footnote reference group like "1; 2; 3"
            nums = [int(x.strip()) for x in part.split(';')]
            for num in nums:
                if num not in footnote_map:
                    footnote_counter[0] += 1
                    footnote_map[num] = footnote_counter[0]
                fn_id = footnote_map[num]
                processed_parts.append(('fn', fn_id))
        else:
            if part:
                processed_parts.append(('text', part))
    
    # Now process bold/italic in text parts
    for ptype, pval in processed_parts:
        if ptype == 'fn':
            runs += make_footnote_ref_xml(pval)
        else:
            # Parse bold and italic
            runs += parse_bold_italic(pval)
    
    return runs



def parse_bold_italic(text):
    """Parse **bold** and *italic* markup"""
    runs = ''
    # Pattern for bold first, then italic
    pattern = r'(\*\*\*(.+?)\*\*\*|\*\*(.+?)\*\*|\*(.+?)\*)'
    last_end = 0
    
    for m in re.finditer(pattern, text):
        # Add text before this match
        before = text[last_end:m.start()]
        if before:
            runs += make_run(before)
        
        if m.group(2):  # ***bold italic***
            runs += make_run(m.group(2), bold=True, italic=True)
        elif m.group(3):  # **bold**
            runs += make_run(m.group(3), bold=True)
        elif m.group(4):  # *italic*
            runs += make_run(m.group(4), italic=True)
        
        last_end = m.end()
    
    # Add remaining text
    remaining = text[last_end:]
    if remaining:
        runs += make_run(remaining)
    
    return runs



def make_paragraph(runs_xml, style=None, center=False):
    """Paragraph XML yaratadi"""
    ppr = ''
    if style or center:
        ppr = '<w:pPr>'
        if style:
            ppr += f'<w:pStyle w:val="{style}"/>'
        if center:
            ppr += '<w:jc w:val="center"/>'
        ppr += '</w:pPr>'
    return f'<w:p>{ppr}{runs_xml}</w:p>'


def make_table_xml(rows):
    """Jadval XML yaratadi"""
    tbl = '<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/>'
    tbl += '<w:tblW w:w="0" w:type="auto"/>'
    tbl += '<w:tblBorders>'
    for border in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
        tbl += f'<w:{border} w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
    tbl += '</w:tblBorders></w:tblPr>'
    
    for row_idx, row in enumerate(rows):
        tbl += '<w:tr>'
        for cell in row:
            tbl += '<w:tc><w:tcPr><w:tcW w:w="0" w:type="auto"/></w:tcPr>'
            cell_rpr = ''
            if row_idx == 0:
                cell_rpr = '<w:rPr><w:b/><w:bCs/></w:rPr>'
            tbl += f'<w:p><w:r>{cell_rpr}<w:t xml:space="preserve">{escape(cell)}</w:t></w:r></w:p>'
            tbl += '</w:tc>'
        tbl += '</w:tr>'
    
    tbl += '</w:tbl>'
    return tbl



def parse_table(lines, start_idx):
    """Markdown jadvalini parse qiladi, rows listini qaytaradi"""
    rows = []
    i = start_idx
    while i < len(lines) and '|' in lines[i]:
        line = lines[i].strip()
        if line.startswith('|') and not re.match(r'^\|[\s\-\|:]+\|$', line):
            cells = [c.strip() for c in line.split('|')[1:-1]]
            rows.append(cells)
        i += 1
    return rows, i


def process_markdown(content, refs):
    """Markdown matnini DOCX body XML ga o'giradi"""
    # Remove everything from FOYDALANILGAN ADABIYOTLAR to ILOVALAR
    # We'll keep ILOVALAR section
    
    # Find main content sections
    lines = content.split('\n')
    
    body_xml = ''
    footnote_map = {}  # ref_num -> footnote_id
    footnote_counter = [1]  # Start from 2 (0,1 reserved for separator/continuation)
    
    i = 0
    in_code_block = False
    skip_until_ilovalar = False
    
    while i < len(lines):
        line = lines[i]
        
        # Skip code blocks
        if line.strip().startswith('```'):
            in_code_block = not in_code_block
            i += 1
            continue
        
        if in_code_block:
            i += 1
            continue

        # Skip FOYDALANILGAN ADABIYOTLAR section
        if 'FOYDALANILGAN ADABIYOTLAR' in line and line.strip().startswith('#'):
            skip_until_ilovalar = True
            i += 1
            continue
        
        if skip_until_ilovalar:
            if line.strip().startswith('## ILOVALAR') or line.strip().startswith('### Ilova'):
                skip_until_ilovalar = False
            else:
                i += 1
                continue

        stripped = line.strip()
        
        # Empty line
        if not stripped:
            i += 1
            continue
        
        # Horizontal rule
        if stripped == '---' or stripped == '***':
            i += 1
            continue
        
        # Table
        if '|' in stripped and stripped.startswith('|'):
            rows, new_i = parse_table(lines, i)
            if rows:
                body_xml += make_table_xml(rows)
                body_xml += make_paragraph('')  # empty para after table
            i = new_i
            continue
        
        # Headings
        if stripped.startswith('# '):
            text = stripped[2:].strip()
            runs = parse_inline(text, footnote_map, footnote_counter)
            body_xml += make_paragraph(runs, style='Heading1', center=True)
            i += 1
            continue
        
        if stripped.startswith('## '):
            text = stripped[3:].strip()
            runs = parse_inline(text, footnote_map, footnote_counter)
            body_xml += make_paragraph(runs, style='Heading2', center=True)
            i += 1
            continue
        
        if stripped.startswith('### '):
            text = stripped[4:].strip()
            runs = parse_inline(text, footnote_map, footnote_counter)
            body_xml += make_paragraph(runs, style='Heading3')
            i += 1
            continue
        
        # Regular paragraph (may contain multiple list items)
        if stripped.startswith('- '):
            text = stripped[2:]
            runs = parse_inline(text, footnote_map, footnote_counter)
            # Add bullet character
            bullet_run = make_run('- ')
            body_xml += make_paragraph(bullet_run + runs)
            i += 1
            continue
        
        if re.match(r'^\d+\.\s', stripped):
            runs = parse_inline(stripped, footnote_map, footnote_counter)
            body_xml += make_paragraph(runs)
            i += 1
            continue
        
        # Normal paragraph
        runs = parse_inline(stripped, footnote_map, footnote_counter)
        body_xml += make_paragraph(runs)
        i += 1
    
    return body_xml, footnote_map



def build_footnotes_xml(footnote_map, refs):
    """footnotes.xml faylini yaratadi"""
    header = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:footnotes xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:footnote w:type="separator" w:id="-1">
    <w:p><w:r><w:separator/></w:r></w:p>
  </w:footnote>
  <w:footnote w:type="continuationSeparator" w:id="0">
    <w:p><w:r><w:continuationSeparator/></w:r></w:p>
  </w:footnote>
'''
    footnotes_body = ''
    # Sort by footnote_id
    sorted_items = sorted(footnote_map.items(), key=lambda x: x[1])
    
    for ref_num, fn_id in sorted_items:
        ref_text = refs.get(ref_num, f"Manba No{ref_num}")
        ref_text_escaped = escape(ref_text)
        footnotes_body += f'''  <w:footnote w:id="{fn_id}">
    <w:p>
      <w:pPr><w:pStyle w:val="FootnoteText"/></w:pPr>
      <w:r><w:rPr><w:rStyle w:val="FootnoteReference"/></w:rPr><w:footnoteRef/></w:r>
      <w:r><w:t xml:space="preserve"> {ref_text_escaped}</w:t></w:r>
    </w:p>
  </w:footnote>
'''
    
    footer = '</w:footnotes>'
    return header + footnotes_body + footer



def build_document_xml(body_xml):
    """word/document.xml faylini yaratadi"""
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
            xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:body>
{body_xml}
    <w:sectPr>
      <w:pgSz w:w="11906" w:h="16838"/>
      <w:pgMar w:top="1134" w:right="850" w:bottom="1134" w:left="1701" w:header="708" w:footer="708" w:gutter="0"/>
      <w:footnotePr>
        <w:numFmt w:val="decimal"/>
      </w:footnotePr>
    </w:sectPr>
  </w:body>
</w:document>'''



def create_docx(output_path, content, refs):
    """DOCX faylni yaratadi"""
    print("Matnni qayta ishlamoqda...")
    body_xml, footnote_map = process_markdown(content, refs)
    
    print(f"  {len(footnote_map)} ta footnote yaratildi")
    
    print("DOCX faylni yig'moqda...")
    document_xml = build_document_xml(body_xml)
    footnotes_xml = build_footnotes_xml(footnote_map, refs)
    styles_xml = get_styles()
    settings_xml = get_settings()
    content_types = get_content_types()
    rels = get_rels()
    doc_rels = get_document_rels()
    
    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        zf.writestr('[Content_Types].xml', content_types)
        zf.writestr('_rels/.rels', rels)
        zf.writestr('word/_rels/document.xml.rels', doc_rels)
        zf.writestr('word/document.xml', document_xml)
        zf.writestr('word/styles.xml', styles_xml)
        zf.writestr('word/footnotes.xml', footnotes_xml)
        zf.writestr('word/settings.xml', settings_xml)
    
    file_size = os.path.getsize(output_path)
    print(f"\nDOCX fayl yaratildi: {output_path}")
    print(f"Fayl hajmi: {file_size / 1024:.1f} KB")
    print(f"Footnotelar soni: {len(footnote_map)}")



def main():
    md_path = '/projects/sandbox/informatika/dissertatsiya.md'
    output_path = '/projects/sandbox/informatika/dissertatsiya.docx'
    
    print("=" * 60)
    print("PhD DISSERTATSIYA - DOCX YARATISH")
    print("Mavzu: Bo'lajak informatika o'qituvchilarini metodik")
    print("       tayyorgarligini rivojlantirish texnologiyalari")
    print("Format: Times New Roman 14pt, 1.5 interval, footnote")
    print("=" * 60)
    
    print(f"\nManba fayl: {md_path}")
    
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    print(f"Manba hajmi: {len(content)} belgi")
    
    # Extract references
    refs = extract_refs_from_content(content)
    print(f"Adabiyotlar ro'yxatidan {len(refs)} ta manba topildi")
    
    # Fill missing refs
    for i in range(1, 240):
        if i not in refs:
            refs[i] = f"Qarang: Foydalanilgan adabiyotlar ro'yxati, manba No{i}."
    
    # Create DOCX
    create_docx(output_path, content, refs)
    
    print("\n" + "=" * 60)
    print("TAYYOR! Dissertatsiya DOCX formatida saqlandi.")
    print("Xususiyatlari:")
    print("  - Shrift: Times New Roman, 14 pt")
    print("  - Interval: 1.5 (360 twips)")
    print("  - Sahifa: A4, chapdan 3cm, o'ngdan 1.5cm")
    print("  - Snoskalar: Sahifa pastida footnote sifatida")
    print("  - Tekislash: Ikkala tomonga (justify)")
    print("=" * 60)


if __name__ == '__main__':
    main()

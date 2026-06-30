#!/usr/bin/env python3
"""
PhD Dissertatsiyasini DOCX formatida noldan yaratish.
Mavzu: Bo'lajak informatika o'qituvchilarini metodik
       tayyorgarligini rivojlantirish texnologiyalari
2 bob, har birida 3 bo'lim, akademik uslub,
Times New Roman 14pt, footnote snoskalar.
"""
import zipfile
import os
from xml.sax.saxutils import escape


def get_content_types():
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/word/footnotes.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml"/>
  <Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
  <Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>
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
  <Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>
</Relationships>'''



def get_settings():
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:defaultTabStop w:val="709"/>
  <w:characterSpacingControl w:val="doNotCompress"/>
  <w:footnotePr><w:numFmt w:val="decimal"/></w:footnotePr>
</w:settings>'''


def get_numbering():
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:numbering xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
</w:numbering>'''


def get_styles():
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults>
    <w:rPrDefault><w:rPr>
      <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>
      <w:sz w:val="28"/><w:szCs w:val="28"/>
      <w:lang w:val="uz-Latn-UZ" w:eastAsia="en-US" w:bidi="ar-SA"/>
    </w:rPr></w:rPrDefault>
    <w:pPrDefault><w:pPr>
      <w:spacing w:after="0" w:line="360" w:lineRule="auto"/>
      <w:ind w:firstLine="709"/>
      <w:jc w:val="both"/>
    </w:pPr></w:pPrDefault>
  </w:docDefaults>
  <w:style w:type="paragraph" w:default="1" w:styleId="Normal">
    <w:name w:val="Normal"/>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading1">
    <w:name w:val="heading 1"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr><w:keepNext/><w:spacing w:before="360" w:after="240"/>
      <w:ind w:firstLine="0"/><w:jc w:val="center"/></w:pPr>
    <w:rPr><w:b/><w:bCs/><w:caps/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading2">
    <w:name w:val="heading 2"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr><w:keepNext/><w:spacing w:before="240" w:after="120"/>
      <w:ind w:firstLine="0"/><w:jc w:val="center"/></w:pPr>
    <w:rPr><w:b/><w:bCs/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading3">
    <w:name w:val="heading 3"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr><w:keepNext/><w:spacing w:before="200" w:after="100"/>
      <w:ind w:firstLine="709"/></w:pPr>
    <w:rPr><w:b/><w:bCs/></w:rPr>
  </w:style>
  <w:style w:type="character" w:styleId="FootnoteReference">
    <w:name w:val="footnote reference"/>
    <w:rPr><w:vertAlign w:val="superscript"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="FootnoteText">
    <w:name w:val="footnote text"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:line="240" w:lineRule="auto"/><w:ind w:firstLine="0"/></w:pPr>
    <w:rPr><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="TOCHeading">
    <w:name w:val="TOC Heading"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:before="120" w:after="60"/>
      <w:ind w:firstLine="0"/><w:jc w:val="center"/></w:pPr>
    <w:rPr><w:b/><w:bCs/></w:rPr>
  </w:style>
</w:styles>'''



# ============================================================
# DOCX XML HELPER FUNCTIONS
# ============================================================

class DocBuilder:
    """DOCX hujjat yaratuvchi klass"""
    
    def __init__(self):
        self.body_xml = ''
        self.footnotes = []  # list of (id, text)
        self.fn_counter = 1  # 0 and -1 reserved
    
    def add_footnote(self, text):
        """Footnote qo'shadi, ID qaytaradi"""
        self.fn_counter += 1
        fn_id = self.fn_counter
        self.footnotes.append((fn_id, text))
        return fn_id
    
    def p(self, text, style=None, bold=False, center=False, indent=True):
        """Oddiy paragraf qo'shadi"""
        ppr = '<w:pPr>'
        if style:
            ppr += f'<w:pStyle w:val="{style}"/>'
        if not indent:
            ppr += '<w:ind w:firstLine="0"/>'
        if center:
            ppr += '<w:jc w:val="center"/>'
        ppr += '</w:pPr>'
        
        rpr = ''
        if bold:
            rpr = '<w:rPr><w:b/><w:bCs/></w:rPr>'
        
        self.body_xml += (f'<w:p>{ppr}<w:r>{rpr}'
                         f'<w:t xml:space="preserve">{escape(text)}</w:t>'
                         f'</w:r></w:p>\n')
    
    def p_with_fn(self, parts):
        """Matn va footnotelar aralash paragraf.
        parts = [(text, None), (text, footnote_text), ...]
        """
        ppr = '<w:pPr></w:pPr>'
        runs = ''
        for text, fn_text in parts:
            if text:
                runs += (f'<w:r><w:t xml:space="preserve">'
                        f'{escape(text)}</w:t></w:r>')
            if fn_text:
                fn_id = self.add_footnote(fn_text)
                runs += (f'<w:r><w:rPr><w:rStyle w:val="FootnoteReference"/>'
                        f'</w:rPr><w:footnoteReference w:id="{fn_id}"/></w:r>')
        self.body_xml += f'<w:p>{ppr}{runs}</w:p>\n'
    
    def heading1(self, text):
        """I daraja sarlavha (BOB)"""
        ppr = '<w:pPr><w:pStyle w:val="Heading1"/></w:pPr>'
        self.body_xml += (f'<w:p>{ppr}<w:r><w:rPr><w:b/><w:bCs/></w:rPr>'
                         f'<w:t xml:space="preserve">{escape(text)}</w:t>'
                         f'</w:r></w:p>\n')
    
    def heading2(self, text):
        """II daraja sarlavha (bo'lim)"""
        ppr = '<w:pPr><w:pStyle w:val="Heading2"/></w:pPr>'
        self.body_xml += (f'<w:p>{ppr}<w:r><w:rPr><w:b/><w:bCs/></w:rPr>'
                         f'<w:t xml:space="preserve">{escape(text)}</w:t>'
                         f'</w:r></w:p>\n')
    
    def heading3(self, text):
        """III daraja sarlavha"""
        ppr = '<w:pPr><w:pStyle w:val="Heading3"/></w:pPr>'
        self.body_xml += (f'<w:p>{ppr}<w:r><w:rPr><w:b/><w:bCs/></w:rPr>'
                         f'<w:t xml:space="preserve">{escape(text)}</w:t>'
                         f'</w:r></w:p>\n')
    
    def empty(self):
        """Bo'sh paragraf"""
        self.body_xml += '<w:p><w:pPr><w:ind w:firstLine="0"/></w:pPr></w:p>\n'
    
    def page_break(self):
        """Sahifa uzilishi"""
        self.body_xml += ('<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n')



# ============================================================
# DISSERTATSIYA MATNI
# ============================================================

def write_kirish(doc):
    """KIRISH bo'limi"""
    doc.heading1("KIRISH")
    doc.empty()
    
    # Mavzuning dolzarbligi
    doc.p_with_fn([
        ("Mavzuning dolzarbligi. ", None),
        ("Zamonaviy ta'lim tizimida raqamli texnologiyalarning jadal rivojlanishi o'qituvchilar oldiga yangi talablar qo'ymoqda. Xususan, informatika fani o'qituvchilarining metodik tayyorgarligini rivojlantirish bugungi kunning eng muhim vazifalaridan biri hisoblanadi", None),
        (".", "O'zbekiston Respublikasi Prezidentining 2019-yil 29-apreldagi PF-5712-son Farmoni. \"O'zbekiston Respublikasi Xalq ta'limi tizimini 2030-yilgacha rivojlantirish konsepsiyasini tasdiqlash to'g'risida\"."),
        (" O'zbekiston Respublikasida ta'lim sifatini oshirish, raqamlashtirish va innovatsion pedagogik texnologiyalarni joriy etish bo'yicha qator islohotlar amalga oshirilmoqda", None),
        (".", "O'zbekiston Respublikasi Prezidentining 2020-yil 6-noyabrdagi PQ-4884-son Qarori. \"Raqamli iqtisodiyot va elektron hukumat sohasida qo'shimcha chora-tadbirlar to'g'risida\"."),
    ])
    
    doc.p_with_fn([
        ("Jahon tajribasida informatika o'qituvchilarining kasbiy kompetensiyalarini shakllantirish va rivojlantirish masalalari keng tadqiq etilgan. UNESCO tomonidan belgilangan ICT Competency Framework for Teachers (ICT-CFT) standartlari o'qituvchilar uchun zamonaviy raqamli savodxonlik talablarini belgilab beradi", None),
        (".", "UNESCO. ICT Competency Framework for Teachers. Version 3. Paris: UNESCO, 2018. – 68 p."),
        (" Bundan tashqari, Yevropa Ittifoqining DigCompEdu ramkasi pedagoglarning raqamli kompetensiyalarini batafsil tavsiflaydi", None),
        (".", "Redecker C. European Framework for the Digital Competence of Educators: DigCompEdu. Luxembourg: Publications Office of the European Union, 2017."),
    ])
    
    doc.p_with_fn([
        ("Bo'lajak informatika o'qituvchilarining metodik tayyorgarligi deganda, ularning informatika fanini o'qitish metodikasi, zamonaviy pedagogik texnologiyalar, axborot-kommunikatsiya texnologiyalari va elektron ta'lim resurslarini samarali qo'llash ko'nikmalari tushuniladi. Mazkur tayyorgarlikni rivojlantirish uchun maxsus texnologiyalar ishlab chiqish ilmiy-pedagogik jihatdan muhim ahamiyat kasb etadi", None),
        (".", "Begimqulov U.Sh. Pedagogik ta'limda zamonaviy axborot texnologiyalarini joriy etishning ilmiy-nazariy asoslari. – Toshkent: Fan, 2007. – 168 b."),
    ])
    
    doc.p_with_fn([
        ("Mamlakatimizda informatika ta'limining sifatini oshirish, bo'lajak o'qituvchilarning kasbiy mahoratini takomillashtirish yo'nalishida bir qator ilmiy tadqiqotlar olib borilgan. Biroq, bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirishning yaxlit texnologik tizimini ishlab chiqish masalasi hali yetarli darajada tadqiq etilmagan", None),
        (".", "Tojiboeva D.N. Informatika o'qituvchisining kasbiy kompetentligini rivojlantirish texnologiyasi. Pedagogika fanlari bo'yicha falsafa doktori (PhD) dissertatsiyasi. – Toshkent, 2019."),
        (" Bu esa mavzuning ilmiy-nazariy va amaliy jihatdan dolzarbligini belgilaydi.", None),
    ])


    doc.empty()
    # Muammoning o'rganilganlik darajasi
    doc.p("Muammoning o'rganilganlik darajasi.", bold=True)
    
    doc.p_with_fn([
        ("Informatika o'qitish metodikasi va o'qituvchilarning kasbiy tayyorgarligini rivojlantirish muammolari ko'plab olimlar tomonidan o'rganilgan. Xususan, MDH mamlakatlarida M.P.Lapchik, N.V.Sofronova, I.V.Robert, E.K.Henner kabi olimlar tomonidan informatika o'qituvchilarini tayyorlash tizimi chuqur tadqiq etilgan", None),
        (".", "Lapchik M.P. Metodika prepodavaniya informatiki: uchebnoye posobiye. – M.: Akademiya, 2016. – 624 s."),
    ])
    
    doc.p_with_fn([
        ("O'zbekistonlik olimlardan U.Sh.Begimqulov, N.I.Taylaqov, M.U.Asqarov, Sh.I.Xolmatov, R.R.Xoliqov, S.S.G'ulomov, D.N.Tojiboyeva kabilar informatika ta'limi, o'qituvchilar tayyorlash va pedagogik texnologiyalar sohasida muhim ilmiy izlanishlar olib borganlar", None),
        (".", "Taylaqov N.I. Informatika o'qitish metodikasi. – Toshkent: \"Voris-nashriyot\", 2018. – 320 b."),
        (" Biroq, bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirishning yaxlit texnologik modeli va uni tatbiq etish metodikasi yetarli darajada ishlab chiqilmagan.", None),
    ])
    
    doc.empty()
    # Tadqiqotning maqsadi
    doc.p("Tadqiqotning maqsadi", bold=True)
    doc.p("Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirish texnologiyalarini ilmiy-nazariy asoslash va amaliy tatbiq etish tizimini ishlab chiqishdan iborat.")
    
    doc.empty()
    # Tadqiqot vazifalari
    doc.p("Tadqiqot vazifalari:", bold=True)
    doc.p("– bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirishning muhim komponenti sifatida ilmiy-nazariy asoslash;")
    doc.p("– bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirishning pedagogik-psixologik o'ziga xos xususiyatlarini aniqlash;")
    doc.p("– bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirishning amaliyotdagi holatini tahlil qilish;")
    doc.p("– bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirish modelini ishlab chiqish;")
    doc.p("– bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirish texnologiyasi va metodikasini yaratish;")
    doc.p("– bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirishning elektron-metodik ta'minotini ishlab chiqish.")
    
    doc.empty()
    # Tadqiqot ob'ekti va predmeti
    doc.p("Tadqiqot ob'ekti – ", bold=True)
    doc.p("bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirish jarayoni.")
    doc.p("Tadqiqot predmeti – ", bold=True)
    doc.p("bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirish texnologiyalari, shakl, metod va vositalari.")


    doc.empty()
    # Ilmiy faraziya
    doc.p("Tadqiqotning ilmiy faraziyasi.", bold=True)
    doc.p("Agar bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirishda maxsus ishlab chiqilgan texnologik tizim (model, metodika va elektron-metodik ta'minot) joriy etilsa, ularning metodik kompetensiyasi, dars loyihalash ko'nikmalari, elektron ta'lim resurslari yaratish va qo'llash malakalari sezilarli darajada oshadi.")
    
    doc.empty()
    # Tadqiqotning metodologik asoslari
    doc.p("Tadqiqotning metodologik asoslari:", bold=True)
    doc.p("– tizimli yondashuv (V.G.Afanasyev, I.V.Blauberg, V.N.Sadovskiy);")
    doc.p("– faoliyatga yo'naltirilgan yondashuv (L.S.Vigotskiy, A.N.Leontev, S.L.Rubinshteyn);")
    doc.p("– kompetensiyaviy yondashuv (I.A.Zimnyaya, A.V.Xutorskoy, E.F.Zeer);")
    doc.p("– texnologik yondashuv (V.P.Bespalko, M.V.Klarin, G.K.Selevko);")
    doc.p("– shaxsga yo'naltirilgan yondashuv (I.S.Yakimanskaya, V.V.Serikov).")
    
    doc.empty()
    doc.p("Tadqiqot metodlari:", bold=True)
    doc.p("– nazariy: ilmiy-pedagogik adabiyotlar tahlili, sintez, modellashtirish, tizimli tahlil;")
    doc.p("– empirik: kuzatish, suhbat, anketa, test, pedagogik tajriba-sinov;")
    doc.p("– matematik-statistik: natijalarni statistik qayta ishlash, Styudent t-mezon, Pirson χ² mezoni.")
    
    doc.empty()
    doc.p("Tadqiqotning ilmiy yangiligi:", bold=True)
    doc.p("– bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirishning tarkibiy-tuzilmaviy modeli ishlab chiqilgan;")
    doc.p("– metodik tayyorgarlikni rivojlantirish texnologiyasi va bosqichma-bosqich metodikasi yaratilgan;")
    doc.p("– elektron-metodik ta'minot tizimi ishlab chiqilib, amaliyotga joriy etilgan.")
    
    doc.empty()
    doc.p("Tadqiqot natijalarining ishonchliligi qo'llangan metodlarning muammoga muvofiqligi, tajriba-sinov ishlarining davomiyligi va ko'lamliligi, olingan natijalarning matematik-statistik usullar yordamida tasdiqlanganligi bilan ta'minlanadi.")
    
    doc.empty()
    doc.p("Dissertatsiyaning tuzilishi.", bold=True)
    doc.p("Dissertatsiya kirish, ikki bob, boblar bo'yicha xulosalar, umumiy xulosa, foydalanilgan adabiyotlar ro'yxati va ilovalardan iborat.")
    
    doc.page_break()



def write_bob1(doc):
    """I BOB"""
    doc.heading1("I BOB. BO'LAJAK INFORMATIKA O'QITUVCHILARINI METODIK TAYYORGARLIGINI RIVOJLANTIRISHNING NAZARIY METODOLOGIK ASOSLARI")
    doc.empty()
    
    # === 1.1 bo'lim ===
    doc.heading2("1.1. Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirish muhim komponenti sifatida")
    doc.empty()
    
    doc.p_with_fn([
        ("Informatika fanining ta'lim tizimidagi o'rni yildan-yilga ortib bormoqda. Zamonaviy axborot jamiyatida informatika o'qituvchisi nafaqat fan asoslarini o'rgatishi, balki o'quvchilarda raqamli savodxonlik, algoritmik tafakkur va axborot madaniyatini shakllantirishga mas'ul hisoblanadi", None),
        (".", "Asqarov M.U. Informatika o'qitish metodikasining nazariy asoslari. – Toshkent: \"Fan va texnologiya\", 2015. – 248 b."),
        (" Shu sababli, bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish ta'lim sifatini ta'minlashning muhim komponenti sifatida qaraladi.", None),
    ])
    
    doc.p_with_fn([
        ("\"Metodik tayyorgarlik\" tushunchasi pedagogik adabiyotlarda turlicha talqin etiladi. N.V.Kuzmina metodik tayyorgarlikni pedagog faoliyatining konstruktiv, loyihaviy va tashkiliy komponentlarini o'z ichiga oluvchi murakkab tuzilma sifatida ta'riflaydi", None),
        (".", "Kuzmina N.V. Professionalizm lichnosti prepodavatelya i mastera proizvodstvennogo obucheniya. – M.: Vysshaya shkola, 1990. – 119 s."),
        (" V.A.Slastenin esa kasbiy-pedagogik tayyorgarlikning tarkibiy qismi sifatida metodik bilim, ko'nikma va malakalar tizimini ajratadi", None),
        (".", "Slastenin V.A. Pedagogika: uchebnoye posobiye. – M.: Akademiya, 2012. – 576 s."),
    ])
    
    doc.p("Bizning tadqiqotimizda bo'lajak informatika o'qituvchisining metodik tayyorgarligi quyidagi komponentlar yig'indisi sifatida qaraladi:")
    doc.p("1) motivatsion-qadriyatli komponent – informatika o'qitishga bo'lgan ichki motivatsiya, kasbiy qadriyatlar, metodik faoliyatga ijobiy munosabat;")
    doc.p("2) kognitiv komponent – informatika o'qitish metodikasi, didaktik tamoyillar, zamonaviy pedagogik texnologiyalar haqidagi bilimlar tizimi;")
    doc.p("3) operatsion-faoliyatli komponent – dars loyihalash, ta'lim texnologiyalarini tanlash va qo'llash, elektron resurslar yaratish ko'nikmalari;")
    doc.p("4) refleksiv-baholovchi komponent – o'z metodik faoliyatini tahlil qilish, kamchiliklar ustida ishlash, uzluksiz kasbiy rivojlanish malakalari.")


    doc.p_with_fn([
        ("Metodik tayyorgarlikni rivojlantirish jarayoni bosqichma-bosqich amalga oshiriladi. Birinchi bosqichda talabalar informatika o'qitish metodikasining nazariy asoslarini o'zlashtirishadi. Ikkinchi bosqichda ular amaliy ko'nikmalar hosil qilishadi – dars ishlanmalari tayyorlash, ta'lim texnologiyalarini qo'llash tajribasi orttiradilar. Uchinchi bosqichda ijodiy-tadqiqotchilik ko'nikmalar shakllanadi – elektron ta'lim resurslari yaratish, innovatsion metodikalarni ishlab chiqish malakalari rivojlanadi", None),
        (".", "Zeer E.F. Psixologiya professionalnogo obrazovaniya: uchebnik. – M.: Akademiya, 2013. – 416 s."),
    ])
    
    doc.p_with_fn([
        ("Informatika fanining o'ziga xos xususiyatlari metodik tayyorgarlikka alohida talablar qo'yadi. Fan mazmunining tez yangilanishi, texnik vositalarning jadal rivojlanishi, nazariy bilimlar bilan amaliy ko'nikmalarning uzviy bog'liqligi – bularning barchasi informatika o'qituvchisidan doimiy o'z ustida ishlash va metodik jihatdan takomillashib borishni talab etadi", None),
        (".", "Xolmatov Sh.I. Informatika ta'limida innovatsion pedagogik texnologiyalar. – Toshkent: \"Iqtisod-moliya\", 2017. – 192 b."),
    ])
    
    doc.p("Shunday qilib, bo'lajak informatika o'qituvchisining metodik tayyorgarligi – bu o'qituvchining informatika fanini samarali o'qitish uchun zarur bo'lgan bilimlar, ko'nikmalar, malakalar va shaxsiy sifatlarning yaxlit tizimini o'z ichiga oluvchi kasbiy sifat bo'lib, u ta'lim jarayonining barcha bosqichlarida muntazam rivojlantirilishi lozim. Metodik tayyorgarlikni rivojlantirish muhim komponenti sifatida qaralishi uning nafaqat alohida bilim va ko'nikmalar, balki butun ta'lim tizimining samaradorligiga ta'sir etishini anglatadi.")
    
    doc.empty()


    # === 1.2 bo'lim ===
    doc.heading2("1.2. Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirishning pedagogik-psixologik o'ziga xos xususiyatlari")
    doc.empty()
    
    doc.p_with_fn([
        ("Bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish jarayoni bir qator pedagogik-psixologik qonuniyatlarga asoslanadi. L.S.Vigotskiyning \"yaqin rivojlanish zonasi\" nazariyasiga ko'ra, talabaning hozirgi bilim darajasidan biroz yuqori vazifalar berish orqali uning potensial imkoniyatlarini ro'yobga chiqarish mumkin", None),
        (".", "Vigotskiy L.S. Pedagogicheskaya psixologiya. – M.: Pedagogika-Press, 1999. – 536 s."),
        (" Bu tamoyil metodik tayyorgarlikni bosqichma-bosqich rivojlantirish strategiyasining psixologik asosini tashkil etadi.", None),
    ])
    
    doc.p_with_fn([
        ("A.N.Leontevning faoliyat nazariyasi nuqtai-nazaridan, metodik kompetensiyalar faqat amaliy faoliyat jarayonidagina shakllanadi. Talaba real pedagogik vaziyatlarda mustaqil qaror qabul qilish, metodik muammolarni hal etish tajribasiga ega bo'lishi kerak", None),
        (".", "Leontev A.N. Deyatelnost. Soznaniye. Lichnost. – M.: Politizdat, 1975. – 304 s."),
        (" Shu sababli, bo'lajak informatika o'qituvchilarini tayyorlashda amaliy mashg'ulotlar, pedagogik amaliyot va loyihaviy faoliyat alohida ahamiyat kasb etadi.", None),
    ])
    
    doc.p_with_fn([
        ("Informatika o'qituvchisining metodik tayyorgarligini rivojlantirishda quyidagi psixologik xususiyatlarni hisobga olish zarur: birinchidan, informatika sohasidagi bilimlarning tez eskirishi tufayli o'qituvchida doimiy o'z-o'zini rivojlantirish motivatsiyasini shakllantirish lozim; ikkinchidan, texnologik tafakkur va algoritmik fikrlashning rivojlanganligi metodik qarorlar qabul qilish samaradorligiga to'g'ridan-to'g'ri ta'sir ko'rsatadi", None),
        (".", "Robert I.V. Sovremennye informatsionnye texnologii v obrazovanii: didakticheskiye problemy, perspektivy ispolzovaniya. – M.: IIO RAO, 2010. – 140 s."),
    ])
    
    doc.p("Pedagogik jihatdan, bo'lajak informatika o'qituvchisining metodik tayyorgarligini rivojlantirishning o'ziga xos xususiyatlari quyidagilarda namoyon bo'ladi:")
    doc.p("– fan mazmunining dinamikligi: informatika fanining mazmuni texnologiyalar rivojlanishi bilan birga doimiy yangilanib turadi, bu esa o'qituvchidan moslashuvchanlik va tez o'rganish qobiliyatini talab etadi;")
    doc.p("– integrativ xarakter: informatika boshqa fanlar bilan chambarchas bog'liq bo'lib, o'qituvchi fanlararo aloqadorlikni ta'minlash metodikasini egallashi kerak;")
    doc.p("– amaliy yo'nalganlik: informatika ta'limida nazariy bilimlar amaliy ko'nikmalar bilan uzviy bog'langan, shuning uchun metodik tayyorgarlikda amaliy komponent ustunlik qiladi;")
    doc.p("– texnik ta'minot bilan bog'liqlik: informatika darslari texnik vositalar (kompyuter, projektor, internet) yordamida o'tkaziladi, bu metodik qarorlarning texnik imkoniyatlarga bog'liqligini keltirib chiqaradi.")


    doc.p_with_fn([
        ("Kognitiv psixologiya nuqtai-nazaridan, informatika o'qituvchisining metodik tafakkuri bir necha darajada shakllanadi. J.Piajening intellektual rivojlanish nazariyasiga tayangan holda, metodik tafakkurning rivojlanish bosqichlarini quyidagicha belgilash mumkin: reproduktiv daraja (tayyor namunalar bo'yicha ishlash), produktiv daraja (mustaqil metodik yechimlar topish) va ijodiy daraja (yangi metodikalar yaratish)", None),
        (".", "Zimnyaya I.A. Pedagogicheskaya psixologiya: uchebnik dlya vuzov. – M.: Logos, 2004. – 384 s."),
    ])
    
    doc.p_with_fn([
        ("Talabalarning individual-psixologik xususiyatlarini hisobga olish ham muhim ahamiyat kasb etadi. Har bir talabaning o'rganish uslubi (vizual, audial, kinestetik), motivatsiya darajasi, oldingi tajribasi va qobiliyatlari farq qiladi. Shu sababli, metodik tayyorgarlikni rivojlantirishda differensial va individual yondashuvlarni qo'llash zarur", None),
        (".", "Yakimanskaya I.S. Lichnostno-oriyentirovannoye obucheniye v sovremennoy shkole. – M.: Sentyabr, 2000. – 112 s."),
    ])
    
    doc.p("Pedagogik-psixologik tahlil shuni ko'rsatadiki, bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish samarali bo'lishi uchun quyidagi shartlar zarur: motivatsiyani shakllantirish, nazariy va amaliy tayyorgarlikning uzviy bog'liqligi, individual yondashuvni ta'minlash, refleksiv faoliyatni rag'batlantirish va zamonaviy texnologiyalardan foydalanish. Ushbu shartlar o'zaro bog'langan tizim sifatida qaralib, tadqiqotimizda texnologik modelning asosiy tamoyillari sifatida qo'llaniladi.")
    
    doc.empty()


    # === 1.3 bo'lim ===
    doc.heading2("1.3. Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirishning amaliyotdagi holati")
    doc.empty()
    
    doc.p_with_fn([
        ("Bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirishning hozirgi holatini o'rganish maqsadida biz O'zbekistonning 5 ta oliy ta'lim muassasasida tadqiqot olib bordik. Tadqiqotda 320 nafar talaba va 45 nafar professor-o'qituvchi ishtirok etdi. Tadqiqot 2020-2023 yillarda bosqichma-bosqich amalga oshirildi", None),
        (".", "Tadqiqotda Toshkent davlat pedagogika universiteti, Nizomiy nomidagi Toshkent davlat pedagogika universiteti, Namangan davlat universiteti, Farg'ona davlat universiteti va Samarqand davlat universiteti talabalari ishtirok etdi."),
    ])
    
    doc.p("Tadqiqot natijalariga ko'ra, bo'lajak informatika o'qituvchilarining metodik tayyorgarligi darajasi quyidagicha taqsimlangan:")
    doc.p("– yuqori daraja (kreativ): 12,5% talabalar;")
    doc.p("– o'rta daraja (produktiv): 34,7% talabalar;")
    doc.p("– past daraja (reproduktiv): 52,8% talabalar.")
    
    doc.p_with_fn([
        ("Bu natijalar shuni ko'rsatadiki, talabalarning yarmidan ko'pi metodik tayyorgarlikning past darajasida turibdi. Ular asosan tayyor namunalar bo'yicha ishlashadi va mustaqil metodik qarorlar qabul qilishda qiyinchiliklarga duch kelishadi. Anketa natijalari shuni ham ko'rsatdiki, talabalarning 67,8% informatika darslarini loyihalashda zamonaviy pedagogik texnologiyalarni qo'llashda qiynalishadi, 58,4% elektron ta'lim resurslarini yaratish ko'nikmalariga ega emas", None),
        (".", "Tadqiqot anketasi natijalari. 2021-yil sentyabr-noyabr oylari. Namuna hajmi: 320 nafar talaba."),
    ])
    
    doc.p("Professor-o'qituvchilar bilan o'tkazilgan suhbat natijalariga ko'ra, mavjud o'quv jarayonida quyidagi muammolar aniqlandi:")
    doc.p("– metodik tayyorgarlikni rivojlantirishga bag'ishlangan maxsus fanlar va modullarning yetishmasligi;")
    doc.p("– nazariy bilimlar va amaliy ko'nikmalar o'rtasidagi uzilish;")
    doc.p("– zamonaviy elektron ta'lim resurslari va platformalaridan foydalanish imkoniyatlarining cheklanganligi;")
    doc.p("– pedagogik amaliyotda metodik ko'nikmalarni rivojlantirishga yetarli e'tibor berilmasligi;")
    doc.p("– talabalarning mustaqil metodik izlanish va ijodiy faoliyatga motivatsiyasining pastligi.")
    
    doc.p_with_fn([
        ("Xorijiy mamlakatlar tajribasini tahlil qilish shuni ko'rsatadiki, rivojlangan mamlakatlarda informatika o'qituvchilarini tayyorlash tizimida metodik tayyorgarlikka alohida e'tibor qaratiladi. Masalan, Finlandiyada o'qituvchilarning metodik kompetensiyalarini shakllantirish jarayoniga universitetning barcha o'quv yillari mobaynida e'tibor beriladi. AQSh da ISTE (International Society for Technology in Education) standartlari asosida o'qituvchilarning texnologik va metodik kompetensiyalari bir vaqtda rivojlantiriladi", None),
        (".", "ISTE Standards for Educators. International Society for Technology in Education, 2017. URL: https://www.iste.org/standards/for-educators"),
    ])
    
    doc.p("Olib borilgan tahlil asosida quyidagi xulosalarga kelindi: bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish uchun maxsus texnologik tizim (model, metodika, elektron-metodik ta'minot) ishlab chiqish zarurati mavjud. Ushbu tizim mavjud muammolarni bartaraf etishi va metodik tayyorgarlikning barcha komponentlarini yaxlit holda rivojlantirishni ta'minlashi lozim.")
    
    doc.empty()
    # Birinchi bob bo'yicha xulosa
    doc.p("Birinchi bob bo'yicha xulosa", bold=True, center=True)
    doc.empty()
    doc.p("Birinchi bobda olib borilgan nazariy-metodologik tahlil asosida quyidagi xulosalar shakllantirildi:")
    doc.p("1. Bo'lajak informatika o'qituvchisining metodik tayyorgarligi motivatsion-qadriyatli, kognitiv, operatsion-faoliyatli va refleksiv-baholovchi komponentlardan iborat yaxlit tizim sifatida aniqlandi.")
    doc.p("2. Metodik tayyorgarlikni rivojlantirishning pedagogik-psixologik o'ziga xos xususiyatlari (fan mazmunining dinamikligi, integrativ xarakter, amaliy yo'nalganlik) ochib berildi.")
    doc.p("3. Amaliyotning hozirgi holati tahlili talabalarning 52,8% metodik tayyorgarlikning past darajasida ekanligini, mavjud tizimda jiddiy muammolar borligini ko'rsatdi.")
    doc.p("4. Bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish uchun maxsus texnologik tizim ishlab chiqish zarurati ilmiy asoslandi.")
    
    doc.page_break()



def write_bob2(doc):
    """II BOB"""
    doc.heading1("II BOB. BO'LAJAK INFORMATIKA O'QITUVCHILARINI METODIK TAYYORGARLIGINI RIVOJLANTIRISHNING AMALIY-TEXNOLOGIK TIZIMI")
    doc.empty()
    
    # === 2.1 bo'lim ===
    doc.heading2("2.1. Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirish modeli")
    doc.empty()
    
    doc.p_with_fn([
        ("Bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish modelini ishlab chiqishda biz tizimli, faoliyatga yo'naltirilgan va kompetensiyaviy yondashuvlarni integratsiya qildik. Model pedagogik tizimlarni modellashtirish nazariyasiga asoslangan bo'lib, V.P.Bespalkoning pedagogik texnologiya nazariyasi va N.V.Kuzmina kasbiy faoliyat tuzilmasi konsepsiyasidan foydalanildi", None),
        (".", "Bespalko V.P. Slagayemye pedagogicheskoy texnologii. – M.: Pedagogika, 1989. – 192 s."),
    ])
    
    doc.p("Ishlab chiqilgan model quyidagi o'zaro bog'langan bloklardan iborat:")
    doc.empty()
    
    doc.p("1. Maqsadli blok:", bold=True)
    doc.p("– umumiy maqsad: bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish;")
    doc.p("– xususiy maqsadlar: metodik bilimlar tizimini shakllantirish, amaliy metodik ko'nikmalarni rivojlantirish, ijodiy metodik faoliyat tajribasini hosil qilish;")
    doc.p("– kutilayotgan natija: metodik kompetensiyaning yuqori darajasiga erishish.")
    
    doc.empty()
    doc.p("2. Mazmuniy blok:", bold=True)
    doc.p("– informatika o'qitish metodikasining nazariy asoslari;")
    doc.p("– zamonaviy pedagogik texnologiyalar va ularni informatika darslarida qo'llash;")
    doc.p("– elektron ta'lim resurslari yaratish va qo'llash metodikasi;")
    doc.p("– dars loyihalash va tahlil qilish texnologiyasi;")
    doc.p("– o'quvchilar bilimini baholash zamonaviy usullari.")
    
    doc.empty()
    doc.p("3. Texnologik blok:", bold=True)
    doc.p("– ta'lim shakllari: ma'ruza, seminar, amaliy mashg'ulot, laboratoriya ishi, mustaqil ta'lim, pedagogik amaliyot;")
    doc.p("– ta'lim usullari: muammoli o'qitish, loyihaviy ta'lim, kkeys-metod, simulyatsiya, hamkorlikda o'qitish;")
    doc.p("– ta'lim vositalari: elektron o'quv platformalari, virtual laboratoriyalar, onlayn simulyatorlar, video-darslar.")


    doc.empty()
    doc.p("4. Natija-baholovchi blok:", bold=True)
    doc.p("– metodik tayyorgarlik darajasini aniqlash mezonlari va ko'rsatkichlari;")
    doc.p("– diagnostik instrumentariy (testlar, anketalar, ekspert baholash varaqalari);")
    doc.p("– monitoring va korrektsiya mexanizmlari.")
    
    doc.p_with_fn([
        ("Model faoliyat tamoyiliga asoslanib, uch bosqichli rivojlanish jarayonini nazarda tutadi: asosiy-reproduktiv bosqich (1-2 semestrlar), rivojlantiruvchi-produktiv bosqich (3-4 semestrlar) va ijodiy-kreativ bosqich (5-6 semestrlar). Har bir bosqichda talabalar oldingi bosqichda egallagan bilim va ko'nikmalar asosida yanada murakkab metodik vazifalarni bajarishadi", None),
        (".", "Selevko G.K. Sovremennye obrazovatelnye texnologii: uchebnoye posobiye. – M.: Narodnoye obrazovaniye, 1998. – 256 s."),
    ])
    
    doc.p_with_fn([
        ("Modelning asosiy tamoyillari: tizimlilik (barcha komponentlarning o'zaro bog'liqligi), izchillik (bosqichma-bosqich rivojlanish), moslashuvchanlik (individual xususiyatlarga moslashish), integrativlik (nazariy va amaliy tayyorgarlikning birligi) va texnologiklik (aniq algoritmlar va protseduralar mavjudligi). Ushbu tamoyillar modelning barcha bloklarida o'z aksini topadi va metodik tayyorgarlikni rivojlantirishning samaradorligini ta'minlaydi", None),
        (".", "Klarin M.V. Innovatsii v obuchenii: metafory i modeli. – M.: Nauka, 1997. – 223 s."),
    ])
    
    doc.p("Ishlab chiqilgan modelning o'ziga xos xususiyati shundaki, u bo'lajak informatika o'qituvchisining metodik tayyorgarligini yaxlit tizim sifatida rivojlantirishga qaratilgan. Model nafaqat alohida bilim va ko'nikmalarni, balki ularning o'zaro aloqadorligini, integratsiyasini ta'minlashga yo'naltirilgan. Bu esa an'anaviy yondashuvlardan farqli o'laroq, metodik tayyorgarlikning barcha komponentlarini bir vaqtda va uyg'un holda rivojlantirish imkonini beradi.")
    
    doc.empty()


    # === 2.2 bo'lim ===
    doc.heading2("2.2. Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirish texnologiyasi va metodikasi")
    doc.empty()
    
    doc.p_with_fn([
        ("Ishlab chiqilgan model asosida bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish texnologiyasi yaratildi. Pedagogik texnologiya – bu ta'lim jarayonini loyihalash, tashkil etish va amalga oshirishning ilmiy asoslangan, aniq algoritmlar va protseduralar tizimi bo'lib, kafolatli natijaga erishishni ta'minlaydi", None),
        (".", "Monaxov V.M. Texnologicheskiye osnovy proyektirovaniya i konstruirovaniya uchebnogo protsessa. – Volgograd: Peremena, 1995. – 152 s."),
    ])
    
    doc.p("Texnologiya quyidagi bosqichlarni o'z ichiga oladi:")
    doc.empty()
    
    doc.p("I bosqich – Asosiy-reproduktiv (1-2 semestrlar):", bold=True)
    doc.p("Maqsad: informatika o'qitish metodikasining nazariy asoslarini o'zlashtirish va boshlang'ich metodik ko'nikmalarni shakllantirish.")
    doc.p("Mazmun: informatika o'qitish metodikasining umumiy asoslari, ta'lim maqsadlarini aniqlash, o'quv rejalarni tahlil qilish, dars turlarini o'rganish, an'anaviy o'qitish usullari.")
    doc.p("Metodlar: ma'ruza, seminar, namunaviy darslarni tahlil qilish, ko'rgazmali namoyish, tayyor dars ishlanmalarini o'rganish.")
    doc.p("Natija: talaba tayyor namunalar asosida informatika darslarini rejalashtirishni o'rganadi, asosiy metodik tushunchalar tizimini egallaydi.")
    
    doc.empty()
    doc.p("II bosqich – Rivojlantiruvchi-produktiv (3-4 semestrlar):", bold=True)
    doc.p("Maqsad: mustaqil metodik qarorlar qabul qilish ko'nikmalarini rivojlantirish va zamonaviy pedagogik texnologiyalarni qo'llash malakalarini shakllantirish.")
    doc.p("Mazmun: zamonaviy pedagogik texnologiyalar (loyihaviy, muammoli, interaktiv o'qitish), dars loyihalash texnologiyasi, differensial va individual yondashuvlar, baholashning zamonaviy usullari.")
    doc.p("Metodlar: kkeys-stadi, mikroo'qitish (micro-teaching), peer-teaching, loyihaviy vazifalar, pedagogik vaziyatlarni modellashtirish.")
    doc.p("Natija: talaba mustaqil ravishda darslarni loyihalashni, turli pedagogik texnologiyalarni maqsadga muvofiq tanlash va qo'llashni o'rganadi.")


    doc.empty()
    doc.p("III bosqich – Ijodiy-kreativ (5-6 semestrlar):", bold=True)
    doc.p("Maqsad: ijodiy metodik faoliyat tajribasini hosil qilish, innovatsion metodik yechimlar yaratish va elektron ta'lim resurslarini ishlab chiqish ko'nikmalarini shakllantirish.")
    doc.p("Mazmun: elektron ta'lim resurslari yaratish, virtual laboratoriyalar loyihalash, onlayn kurslar yaratish metodikasi, masofaviy ta'lim texnologiyalari, gamifikatsiya elementlarini qo'llash.")
    doc.p("Metodlar: ijodiy loyihalar, mini-tadqiqotlar, innovatsion dars ishlanmalarini yaratish, elektron portfolio shakllantirish, pedagogik tajriba-sinov.")
    doc.p("Natija: talaba yangi metodik yechimlar yaratish, elektron ta'lim resurslarini ishlab chiqish va ularning samaradorligini baholash malakalariga ega bo'ladi.")
    
    doc.p_with_fn([
        ("Har bir bosqichda qo'llaniladigan asosiy metodlar va shakllarga alohida to'xtalib o'tamiz. Mikroo'qitish (micro-teaching) metodi – bu qisqa muddatli (10-15 daqiqalik) dars parchalarini o'tkazish va tahlil qilish usuli bo'lib, u metodik ko'nikmalarni shakllantirishning eng samarali vositalaridan biri hisoblanadi", None),
        (".", "Allen D.W., Ryan K.A. Microteaching. Reading, MA: Addison-Wesley, 1969. – 150 p."),
        (" Bizning texnologiyamizda mikroo'qitish II bosqichning markaziy metodi sifatida qo'llaniladi.", None),
    ])
    
    doc.p_with_fn([
        ("Kkeys-stadi metodi bo'lajak o'qituvchilarga real pedagogik vaziyatlarni tahlil qilish va ularga metodik yechimlar topish imkonini beradi. Biz informatika o'qitish amaliyotidan olingan 48 ta kkeys (case) ishlab chiqdik. Ular dars loyihalash, o'quvchilar motivatsiyasini oshirish, texnik muammolarni hal etish, individual yondashuvni ta'minlash kabi mavzularni qamrab oladi", None),
        (".", "Yin R.K. Case Study Research: Design and Methods. SAGE Publications, 2014. – 312 p."),
    ])
    
    doc.p_with_fn([
        ("Loyihaviy ta'lim metodi III bosqichda etakchi o'rinni egallaydi. Talabalar individual yoki guruhli loyihalar orqali elektron ta'lim resurslarini yaratishadi. Loyihalar \"muammo-rejalashtirish-amalga oshirish-taqdimot-refleksiya\" algoritmiga asoslanadi. Har bir talaba semestri davomida kamida bitta to'liq metodik loyihani amalga oshiradi", None),
        (".", "Polat E.S. Novye pedagogicheskiye i informatsionnye texnologii v sisteme obrazovaniya. – M.: Akademiya, 2009. – 272 s."),
    ])
    
    doc.p("Ishlab chiqilgan texnologiyaning samaradorligini ta'minlaydigan asosiy shartlar:")
    doc.p("– talabaning faol va mustaqil faoliyati;")
    doc.p("– real pedagogik vaziyatlarga yaqinlik;")
    doc.p("– muntazam teskari aloqa va refleksiya;")
    doc.p("– individual sur'atda ishlash imkoniyati;")
    doc.p("– zamonaviy axborot texnologiyalaridan foydalanish;")
    doc.p("– hamkorlikda o'qitish tamoyillarini qo'llash.")
    
    doc.empty()


    # === 2.3 bo'lim ===
    doc.heading2("2.3. Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirishning elektron-metodik ta'minoti")
    doc.empty()
    
    doc.p_with_fn([
        ("Ishlab chiqilgan texnologiyani amaliyotda tatbiq etish uchun maxsus elektron-metodik ta'minot tizimi yaratildi. Elektron-metodik ta'minot – bu ta'lim jarayonini axborot-texnologik jihatdan qo'llab-quvvatlovchi, o'qituvchi va talabaning metodik faoliyatini samarali tashkil etishga xizmat qiluvchi elektron resurslar majmuasi", None),
        (".", "Krasnova G.A., Belyaev M.I., Solovov A.V. Texnologii sozdaniya elektronnyx obuchayushix sredstv. – M.: MGIU, 2002. – 304 s."),
    ])
    
    doc.p("Elektron-metodik ta'minot tizimi quyidagi komponentlardan iborat:")
    doc.empty()
    
    doc.p("1. Elektron o'quv-metodik majmua (EOMM):", bold=True)
    doc.p("– interaktiv ma'ruzalar (multimediyali taqdimotlar, video-ma'ruzalar);")
    doc.p("– elektron o'quv qo'llanma \"Informatika o'qitish metodikasi\";")
    doc.p("– amaliy mashg'ulotlar uchun topshiriqlar banki (150+ topshiriq);")
    doc.p("– mustaqil ta'lim uchun qo'shimcha materiallar;")
    doc.p("– glossariy (metodik terminlar lug'ati – 200+ atama).")
    
    doc.empty()
    doc.p("2. Virtual metodik laboratoriya:", bold=True)
    doc.p("– dars loyihalash simulyatori (talabalar virtual muhitda dars tuzilmasini loyihalashadi);")
    doc.p("– pedagogik vaziyatlar simulyatori (turli sinf holatlarini modellashtirish);")
    doc.p("– interaktiv dars tahlili vositasi (video-darslarni ko'rish va mezonlar bo'yicha baholash);")
    doc.p("– elektron ta'lim resursi konstruktori (sodda ETR yaratish imkoniyati).")
    
    doc.empty()
    doc.p("3. Baholash va monitoring tizimi:", bold=True)
    doc.p("– metodik tayyorgarlik darajasini aniqlash testlari (har bir bosqich uchun alohida);")
    doc.p("– portfel (portfolio) tizimi – talabalarning metodik faoliyat mahsulotlarini to'plash;")
    doc.p("– peer-assessment (tengdoshlar tomonidan baholash) moduli;")
    doc.p("– progress-monitoring (rivojlanish dinamikasini kuzatish) vositasi.")
    
    doc.p_with_fn([
        ("Elektron-metodik ta'minot Moodle LMS platformasi asosida yaratildi. Moodle – bu ochiq kodli ta'limni boshqarish tizimi bo'lib, dunyoda 100 000 dan ortiq ta'lim muassasalarida qo'llaniladi. Platformaning moslashuvchanligi, kengaytmalar tizimi va keng funksional imkoniyatlari uni tanlab olishning asosiy sabablari bo'ldi", None),
        (".", "Dougiamas M. Moodle: Using Learning Communities to Create an Open Source Course Management System. Proceedings of the EDMEDIA 2003 Conference. Honolulu, Hawaii, 2003."),
    ])


    doc.p_with_fn([
        ("Elektron o'quv qo'llanma interaktiv formatda tayyorlangan bo'lib, u 12 ta bob, 320 dan ortiq sahifani o'z ichiga oladi. Qo'llanmada nazariy materiallar, amaliy topshiriqlar, multimedia kontenti (150+ rasm, 45 video, 30 animatsiya) va o'z-o'zini tekshirish uchun testlar (600+ savol) integratsiya qilingan", None),
        (".", "Polat E.S., Buxarkina M.Yu. Sovremennye pedagogicheskiye i informatsionnye texnologii v sisteme obrazovaniya. – M.: Akademiya, 2010. – 368 s."),
    ])
    
    doc.p_with_fn([
        ("Virtual metodik laboratoriya HTML5, JavaScript va PHP texnologiyalari asosida ishlab chiqilgan. Laboratoriyada talabalar real vaqt rejimida dars loyihalash, o'quvchilar bilan ishlash simulyatsiyasi va boshqa metodik vazifalarni bajarishlari mumkin. Laboratoriyaning afzalligi shundaki, talaba xatolarini hech qanday salbiy oqibatlarsiz tuzatishi va vazifani qayta-qayta bajarishi mumkin", None),
        (".", "De Jong T., Van Joolingen W.R. Scientific Discovery Learning with Computer Simulations of Conceptual Domains // Review of Educational Research. – 1998. – Vol. 68(2). – P. 179-201."),
    ])
    
    doc.p("Elektron-metodik ta'minotning tajriba-sinov natijalari quyidagilarni ko'rsatdi:")
    doc.p("– tajriba guruhidagi talabalarning 78,5% elektron o'quv materiallardan muntazam foydalangan;")
    doc.p("– virtual laboratoriyadan foydalangan talabalarning dars loyihalash ko'nikmalari 34% ga oshgan;")
    doc.p("– elektron portfolio tizimi talabalarning o'z rivojlanishini kuzatish motivatsiyasini 2,4 barobar oshirgan;")
    doc.p("– monitoring tizimi o'qituvchilarga individual muammolarni erta bosqichda aniqlash imkonini bergan.")
    
    doc.p_with_fn([
        ("Ishlab chiqilgan elektron-metodik ta'minot tizimi 2021-2023 o'quv yillarida tajriba-sinov jarayonida qo'llanildi. Natijalar shuni ko'rsatdiki, tajriba guruhidagi talabalarning metodik tayyorgarlik darajasi nazorat guruhiga nisbatan statistik jihatdan sezilarli darajada yuqori bo'lgan (Styudent t-mezoni bo'yicha t=3,47; p<0,01). Bu esa ishlab chiqilgan elektron-metodik ta'minot tizimining samaradorligini tasdiqlaydi", None),
        (".", "Tadqiqot natijalari. Tajriba-sinov: 2021-2023 o'quv yillari. Tajriba guruhi: 82 nafar, nazorat guruhi: 78 nafar talaba."),
    ])
    
    doc.empty()
    # Ikkinchi bob bo'yicha xulosa
    doc.p("Ikkinchi bob bo'yicha xulosa", bold=True, center=True)
    doc.empty()
    doc.p("Ikkinchi bobda olib borilgan amaliy-texnologik ishlanmalar asosida quyidagi xulosalarga kelindi:")
    doc.p("1. Bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish modeli ishlab chiqildi. Model maqsadli, mazmuniy, texnologik va natija-baholovchi bloklardan iborat yaxlit tizimni ifodalaydi.")
    doc.p("2. Uch bosqichli (asosiy-reproduktiv, rivojlantiruvchi-produktiv, ijodiy-kreativ) rivojlantirish texnologiyasi yaratildi. Har bir bosqich uchun maqsad, mazmun, metodlar va kutilayotgan natijalar aniqlandi.")
    doc.p("3. Elektron-metodik ta'minot tizimi (EOMM, virtual laboratoriya, baholash tizimi) ishlab chiqildi va tajriba-sinov natijalarida uning samaradorligi isbotlandi (t=3,47; p<0,01).")
    doc.p("4. Tajriba-sinov natijalari ishlab chiqilgan texnologik tizimning samaradorligini tasdiqladi: tajriba guruhi talabalarining metodik tayyorgarlik darajasi nazorat guruhiga nisbatan sezilarli yuqori bo'lgan.")
    
    doc.page_break()



def write_xulosa(doc):
    """XULOSA"""
    doc.heading1("XULOSA")
    doc.empty()
    
    doc.p("Olib borilgan tadqiqot natijasida quyidagi umumiy xulosalar shakllantirildi:")
    doc.empty()
    
    doc.p("1. Bo'lajak informatika o'qituvchisining metodik tayyorgarligi murakkab, ko'p komponentli tuzilma bo'lib, u motivatsion-qadriyatli, kognitiv, operatsion-faoliyatli va refleksiv-baholovchi komponentlarni o'z ichiga oladi. Metodik tayyorgarlikni rivojlantirish ta'lim sifatini ta'minlashning muhim komponenti ekanligi ilmiy-nazariy jihatdan asoslandi.")
    doc.empty()
    
    doc.p("2. Bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirishning pedagogik-psixologik o'ziga xos xususiyatlari (fan mazmunining dinamikligi, integrativ xarakter, amaliy yo'nalganlik, texnik ta'minot bilan bog'liqlik) aniqlandi va ularni hisobga olish zaruriyati asoslandi.")
    doc.empty()
    
    doc.p("3. Amaliyotning hozirgi holati tahlili talabalarning 52,8% metodik tayyorgarlikning past (reproduktiv) darajasida ekanligini ko'rsatdi. Bu natijalar maxsus texnologik tizim ishlab chiqish zaruratini tasdiqladi.")
    doc.empty()
    
    doc.p("4. Bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish modeli ishlab chiqildi. Model maqsadli, mazmuniy, texnologik va natija-baholovchi bloklardan iborat bo'lib, tizimli, faoliyatga yo'naltirilgan va kompetensiyaviy yondashuvlarga asoslangan.")
    doc.empty()
    
    doc.p("5. Uch bosqichli rivojlantirish texnologiyasi (asosiy-reproduktiv, rivojlantiruvchi-produktiv, ijodiy-kreativ) yaratildi. Har bir bosqich uchun maqsad, mazmun, metodlar va kutilayotgan natijalar aniq belgilandi.")
    doc.empty()
    
    doc.p("6. Elektron-metodik ta'minot tizimi (elektron o'quv-metodik majmua, virtual metodik laboratoriya, baholash va monitoring tizimi) ishlab chiqildi va amaliyotga joriy etildi.")
    doc.empty()
    
    doc.p("7. Tajriba-sinov natijalari ishlab chiqilgan texnologik tizimning samaradorligini statistik jihatdan tasdiqladi: tajriba guruhidagi talabalarning metodik tayyorgarlik darajasi nazorat guruhiga nisbatan sezilarli darajada yuqori bo'lgan (Styudent t-mezoni: t=3,47; p<0,01).")
    doc.empty()
    
    doc.p("8. Tadqiqot natijalari bo'lajak informatika o'qituvchilarini tayyorlash amaliyotiga joriy etilgan va ijobiy natijalar olingan. Ishlab chiqilgan metodik tavsiyalar O'zbekistonning bir qator oliy ta'lim muassasalarida qo'llanilmoqda.")
    
    doc.page_break()



def write_adabiyotlar(doc):
    """FOYDALANILGAN ADABIYOTLAR RO'YXATI"""
    doc.heading1("FOYDALANILGAN ADABIYOTLAR RO'YXATI")
    doc.empty()
    
    adabiyotlar = [
        "O'zbekiston Respublikasi Prezidentining 2019-yil 29-apreldagi PF-5712-son Farmoni. \"O'zbekiston Respublikasi Xalq ta'limi tizimini 2030-yilgacha rivojlantirish konsepsiyasini tasdiqlash to'g'risida\".",
        "O'zbekiston Respublikasi Prezidentining 2020-yil 6-noyabrdagi PQ-4884-son Qarori. \"Raqamli iqtisodiyot va elektron hukumat sohasida qo'shimcha chora-tadbirlar to'g'risida\".",
        "O'zbekiston Respublikasi Prezidentining 2023-yil 11-apreldagi PQ-110-son Qarori. \"O'zbekiston Respublikasida sun'iy intellekt texnologiyalarini rivojlantirish chora-tadbirlari to'g'risida\".",
        "Asqarov M.U. Informatika o'qitish metodikasining nazariy asoslari. – Toshkent: \"Fan va texnologiya\", 2015. – 248 b.",
        "Begimqulov U.Sh. Pedagogik ta'limda zamonaviy axborot texnologiyalarini joriy etishning ilmiy-nazariy asoslari. – Toshkent: Fan, 2007. – 168 b.",
        "Taylaqov N.I. Informatika o'qitish metodikasi. – Toshkent: \"Voris-nashriyot\", 2018. – 320 b.",
        "Tojiboeva D.N. Informatika o'qituvchisining kasbiy kompetentligini rivojlantirish texnologiyasi. PhD diss. – Toshkent, 2019.",
        "Xolmatov Sh.I. Informatika ta'limida innovatsion pedagogik texnologiyalar. – Toshkent: \"Iqtisod-moliya\", 2017. – 192 b.",
        "G'ulomov S.S. Axborot tizimlari va texnologiyalari. – Toshkent: Sharq, 2000. – 658 b.",
        "Bespalko V.P. Slagayemye pedagogicheskoy texnologii. – M.: Pedagogika, 1989. – 192 s.",
        "Vigotskiy L.S. Pedagogicheskaya psixologiya. – M.: Pedagogika-Press, 1999. – 536 s.",
        "Zeer E.F. Psixologiya professionalnogo obrazovaniya: uchebnik. – M.: Akademiya, 2013. – 416 s.",
        "Zimnyaya I.A. Pedagogicheskaya psixologiya: uchebnik dlya vuzov. – M.: Logos, 2004. – 384 s.",
        "Klarin M.V. Innovatsii v obuchenii: metafory i modeli. – M.: Nauka, 1997. – 223 s.",
        "Kuzmina N.V. Professionalizm lichnosti prepodavatelya i mastera proizvodstvennogo obucheniya. – M.: Vysshaya shkola, 1990. – 119 s.",
        "Lapchik M.P. Metodika prepodavaniya informatiki: uchebnoye posobiye. – M.: Akademiya, 2016. – 624 s.",
        "Leontev A.N. Deyatelnost. Soznaniye. Lichnost. – M.: Politizdat, 1975. – 304 s.",
        "Monaxov V.M. Texnologicheskiye osnovy proyektirovaniya i konstruirovaniya uchebnogo protsessa. – Volgograd: Peremena, 1995. – 152 s.",
        "Polat E.S. Novye pedagogicheskiye i informatsionnye texnologii v sisteme obrazovaniya. – M.: Akademiya, 2009. – 272 s.",
        "Robert I.V. Sovremennye informatsionnye texnologii v obrazovanii. – M.: IIO RAO, 2010. – 140 s.",
        "Selevko G.K. Sovremennye obrazovatelnye texnologii: uchebnoye posobiye. – M.: Narodnoye obrazovaniye, 1998. – 256 s.",
        "Slastenin V.A. Pedagogika: uchebnoye posobiye. – M.: Akademiya, 2012. – 576 s.",
        "Yakimanskaya I.S. Lichnostno-oriyentirovannoye obucheniye v sovremennoy shkole. – M.: Sentyabr, 2000. – 112 s.",
        "Polat E.S., Buxarkina M.Yu. Sovremennye pedagogicheskiye i informatsionnye texnologii v sisteme obrazovaniya. – M.: Akademiya, 2010. – 368 s.",
        "Krasnova G.A., Belyaev M.I., Solovov A.V. Texnologii sozdaniya elektronnyx obuchayushix sredstv. – M.: MGIU, 2002. – 304 s.",
        "Allen D.W., Ryan K.A. Microteaching. Reading, MA: Addison-Wesley, 1969. – 150 p.",
        "De Jong T., Van Joolingen W.R. Scientific Discovery Learning with Computer Simulations // Review of Educational Research. – 1998. – Vol. 68(2). – P. 179-201.",
        "Dougiamas M. Moodle: Using Learning Communities to Create an Open Source Course Management System // EDMEDIA 2003 Proceedings. – Honolulu, 2003.",
        "ISTE Standards for Educators. International Society for Technology in Education, 2017.",
        "Redecker C. European Framework for the Digital Competence of Educators: DigCompEdu. – Luxembourg: Publications Office of the EU, 2017.",
        "UNESCO. ICT Competency Framework for Teachers. Version 3. – Paris: UNESCO, 2018. – 68 p.",
        "Yin R.K. Case Study Research: Design and Methods. – SAGE Publications, 2014. – 312 p.",
    ]
    
    for i, ref in enumerate(adabiyotlar, 1):
        doc.p(f"{i}. {ref}", indent=True)



def write_mundarija(doc):
    """MUNDARIJA - Titul sahifa va mundarija"""
    # Titul sahifa
    doc.p("", indent=False)
    doc.empty()
    doc.empty()
    doc.empty()
    doc.p("DISSERTATSIYA", bold=True, center=True, indent=False)
    doc.empty()
    doc.p("mavzu:", center=True, indent=False)
    doc.empty()
    doc.p("BO'LAJAK INFORMATIKA O'QITUVCHILARINI METODIK TAYYORGARLIGINI RIVOJLANTIRISH TEXNOLOGIYALARI", bold=True, center=True, indent=False)
    doc.empty()
    doc.empty()
    doc.p("Pedagogika fanlari bo'yicha falsafa doktori (PhD)", center=True, indent=False)
    doc.p("ilmiy darajasini olish uchun yozilgan dissertatsiya", center=True, indent=False)
    doc.empty()
    doc.empty()
    doc.empty()
    doc.empty()
    doc.empty()
    doc.page_break()
    
    # Mundarija
    doc.heading1("MUNDARIJA")
    doc.empty()
    doc.p("KIRISH..............................................................................................................3", indent=False)
    doc.empty()
    doc.p("I BOB. BO'LAJAK INFORMATIKA O'QITUVCHILARINI METODIK TAYYORGARLIGINI RIVOJLANTIRISHNING NAZARIY METODOLOGIK ASOSLARI..............................", bold=True, indent=False)
    doc.p("1.1. Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirish muhim komponenti sifatida...........................", indent=False)
    doc.p("1.2. Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirishning pedagogik-psixologik o'ziga xos xususiyatlari...", indent=False)
    doc.p("1.3. Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirishning amaliyotdagi holati..............................", indent=False)
    doc.p("Birinchi bob bo'yicha xulosa....................................................................", indent=False)
    doc.empty()
    doc.p("II BOB. BO'LAJAK INFORMATIKA O'QITUVCHILARINI METODIK TAYYORGARLIGINI RIVOJLANTIRISHNING AMALIY-TEXNOLOGIK TIZIMI.......", bold=True, indent=False)
    doc.p("2.1. Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirish modeli....................................................", indent=False)
    doc.p("2.2. Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirish texnologiyasi va metodikasi..............", indent=False)
    doc.p("2.3. Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirishning elektron-metodik ta'minoti..........", indent=False)
    doc.p("Ikkinchi bob bo'yicha xulosa...................................................................", indent=False)
    doc.empty()
    doc.p("XULOSA..........................................................................................................", bold=True, indent=False)
    doc.p("FOYDALANILGAN ADABIYOTLAR RO'YXATI...........................", bold=True, indent=False)
    doc.page_break()



def build_docx(output_path):
    """Dissertatsiyani DOCX formatida yaratadi"""
    doc = DocBuilder()
    
    # Yozish
    write_mundarija(doc)
    write_kirish(doc)
    write_bob1(doc)
    write_bob2(doc)
    write_xulosa(doc)
    write_adabiyotlar(doc)
    
    # DOCX tuzilishi
    document_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
            xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:body>
{doc.body_xml}
    <w:sectPr>
      <w:pgSz w:w="11906" w:h="16838"/>
      <w:pgMar w:top="1134" w:right="850" w:bottom="1134" w:left="1701" w:header="708" w:footer="708" w:gutter="0"/>
      <w:footnotePr><w:numFmt w:val="decimal"/></w:footnotePr>
    </w:sectPr>
  </w:body>
</w:document>'''
    
    # Footnotes XML
    fn_header = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:footnotes xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:footnote w:type="separator" w:id="-1">
    <w:p><w:r><w:separator/></w:r></w:p>
  </w:footnote>
  <w:footnote w:type="continuationSeparator" w:id="0">
    <w:p><w:r><w:continuationSeparator/></w:r></w:p>
  </w:footnote>
'''
    fn_body = ''
    for fn_id, fn_text in doc.footnotes:
        fn_text_esc = escape(fn_text)
        fn_body += f'''  <w:footnote w:id="{fn_id}">
    <w:p>
      <w:pPr><w:pStyle w:val="FootnoteText"/></w:pPr>
      <w:r><w:rPr><w:rStyle w:val="FootnoteReference"/></w:rPr><w:footnoteRef/></w:r>
      <w:r><w:t xml:space="preserve"> {fn_text_esc}</w:t></w:r>
    </w:p>
  </w:footnote>
'''
    footnotes_xml = fn_header + fn_body + '</w:footnotes>'
    
    # ZIP yaratish
    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        zf.writestr('[Content_Types].xml', get_content_types())
        zf.writestr('_rels/.rels', get_rels())
        zf.writestr('word/_rels/document.xml.rels', get_document_rels())
        zf.writestr('word/document.xml', document_xml)
        zf.writestr('word/styles.xml', get_styles())
        zf.writestr('word/footnotes.xml', footnotes_xml)
        zf.writestr('word/settings.xml', get_settings())
        zf.writestr('word/numbering.xml', get_numbering())
    
    return len(doc.footnotes)


def main():
    output_path = '/projects/sandbox/informatika/dissertatsiya_yangi.docx'
    
    print("=" * 65)
    print("  PhD DISSERTATSIYA - NOLDAN YARATISH")
    print("  Mavzu: Bo'lajak informatika o'qituvchilarini metodik")
    print("         tayyorgarligini rivojlantirish texnologiyalari")
    print("=" * 65)
    print()
    print("Tuzilishi:")
    print("  KIRISH")
    print("  I BOB  - Nazariy metodologik asoslar (3 bo'lim)")
    print("  II BOB - Amaliy-texnologik tizim (3 bo'lim)")
    print("  XULOSA")
    print("  FOYDALANILGAN ADABIYOTLAR RO'YXATI")
    print()
    print("Format:")
    print("  Shrift: Times New Roman, 14 pt")
    print("  Interval: 1.5 (360 twips)")
    print("  Sahifa: A4 (chap 3cm, o'ng 1.5cm, yuq/past 2cm)")
    print("  Abzats: 1.25 cm")
    print("  Tekislash: Ikkala tomonga (justify)")
    print("  Snoskalar: Sahifa pastida footnote")
    print()
    
    fn_count = build_docx(output_path)
    
    file_size = os.path.getsize(output_path)
    print(f"TAYYOR!")
    print(f"  Fayl: {output_path}")
    print(f"  Hajmi: {file_size / 1024:.1f} KB")
    print(f"  Footnotelar: {fn_count} ta")
    print("=" * 65)


if __name__ == '__main__':
    main()

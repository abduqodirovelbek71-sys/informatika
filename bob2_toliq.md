# II BOB. БЎЛАЖАК ИНФОРМАТИКА ЎҚИТУВЧИЛАРИНИ МЕТОДИК ТАЙЁРГАРЛИГИНИ РИВОЖЛАНТИРИШНИНГ АМАЛИЙ-ТЕХНОЛОГИК ТИЗИМИ

## 2.1. Бўлажак информатика ўқитувчиларини методик тайёргарлигини ривожлантириш модели

Birinchi bobda olib borilgan nazariy-metodologik tahlil asosida bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish modelini ishlab chiqish zaruriyati ilmiy asoslandi. Ushbu bo'limda modelning nazariy-metodologik asoslari, tarkibiy tuzilmasi, komponentlari va ularning o'zaro funksional aloqadorligi batafsil yoritiladi.

**Pedagogik modellashtirish – ilmiy bilish metodi sifatida.** Modellashtirish zamonaviy pedagogik tadqiqotlarda keng qo'llaniladigan ilmiy bilish usuli hisoblanadi. Pedagogik model – bu o'rganilayotgan pedagogik hodisa yoki jarayonning muhim xususiyatlarini, tuzilmasini, funksiyalarini va rivojlanish qonuniyatlarini aks ettiruvchi ilmiy konstruksiya bo'lib, u real ob'ektni o'rganish, loyihalash va boshqarish uchun xizmat qiladi[^1]. V.V.Kraevskiy ta'kidlashicha, pedagogik modellashtirish nafaqat mavjud holatni tavsiflash, balki pedagogik jarayonni loyihalash va bashorat qilish imkonini ham beradi[^2].

Pedagogik modellashtirish bir nechta muhim funksiyalarni bajaradi: a) tavsiflash funksiyasi – o'rganilayotgan jarayonning hozirgi holatini aks ettirish; b) tushuntirish funksiyasi – jarayon komponentlari o'rtasidagi bog'liqliklarni ochib berish; v) bashorat qilish funksiyasi – jarayonning kelajakdagi natijalarini oldindan ko'rish; g) me'yoriy funksiya – jarayonni loyihalash va amaliyotda tatbiq etish uchun ilmiy asos yaratish; d) evristik funksiya – yangi bilimlar kashf etish va ilmiy tadqiqotlar uchun yo'nalish berish[^3].

V.A.Shtoff modelning umumiy ta'rifini quyidagicha beradi: "Model – bu voqelikdagi ob'ekt yoki jarayonning muhim xususiyatlarini aks ettiruvchi, uni o'rniga o'tib o'rganish imkonini beruvchi tizim"[^4]. Pedagogik kontekstda bu ta'rif shuni anglatadiki, ishlab chiqilgan model real ta'lim jarayonining barcha murakkabliklarini emas, balki uning eng muhim, mohiyatli jihatlarini aks ettiradi va shu asosda jarayonni loyihalash va boshqarish imkonini beradi.

Bizning tadqiqotimizda modellashtirish quyidagi maqsadlarda qo'llanildi:
– bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish jarayonining yaxlit tizimli rasmini yaratish;
– jarayon komponentlari va ularning o'zaro funksional aloqadorligini aniqlash;
– rivojlantirish texnologiyasini ilmiy asoslangan holda loyihalash uchun nazariy baza yaratish;
– jarayonning kutilayotgan natijalarini aniq, diagnostik shaklda belgilash.



**Modelning metodologik asoslari.** Ishlab chiqilgan model quyidagi beshta fundamental metodologik yondashuvning integratsiyasiga asoslanadi:

*1. Tizimli yondashuv* (V.G.Afanasyev, I.V.Blauberg, V.N.Sadovskiy, E.G.Yudin). Tizimli yondashuvga ko'ra, metodik tayyorgarlikni rivojlantirish – bu ko'p komponentli, ierarxik tuzilishga ega, tashqi muhit bilan doimiy o'zaro ta'sirda bo'lgan ochiq dinamik tizimdir[^5]. Tizimli yondashuv modelimizda quyidagi tamoyillarni belgilaydi:

– *yaxlitlik tamoyili* – tizimning xususiyatlari uning qismlarining oddiy yig'indisiga teng emas; metodik tayyorgarlik alohida bilim va ko'nikmalar to'plami emas, balki ularning integratsiyasidan hosil bo'ladigan sifat jihatdan yangi yaxlit tuzilma;
– *tuzilmalilik tamoyili* – tizim aniq belgilangan, o'zaro bog'langan elementlardan (komponentlardan) iborat; har bir komponent o'z funksiyasini bajaradi va boshqa komponentlar bilan o'zaro ta'sirda bo'ladi;
– *ierarxiyalik tamoyili* – tizim kichik tizimlardan (quyi tizimlardan) tashkil topgan bo'lib, o'zi ham kattaroq tizimning (oliy ta'lim tizimining) bir qismi;
– *ochiqlik tamoyili* – tizim tashqi muhit (jamiyat talablari, texnologik rivojlanish, ta'lim standartlari) bilan doimiy o'zaro ta'sirda bo'lib, muhit o'zgarishlariga moslashish qobiliyatiga ega;
– *dinamiklik tamoyili* – tizim vaqt o'tishi bilan o'zgaradi va rivojlanadi, uning komponentlari o'rtasidagi munosabatlar qayta tashkil etilishi mumkin[^6].

*2. Faoliyatga yo'naltirilgan yondashuv* (L.S.Vigotskiy, A.N.Leontev, S.L.Rubinshteyn, P.Ya.Galperin). Bu yondashuv metodik kompetensiyalarning faqat amaliy faoliyat jarayonida shakllanishi va rivojlanishi mumkinligini ilmiy asoslaydi[^7]. Yondashuv modelimizda quyidagi tamoyillarni belgilaydi:

– *faollik tamoyili* – talaba passiv "bilim qabul qiluvchi" emas, balki ta'lim jarayonining faol ishtirokchisi, o'z rivojlanishining sub'ekti;
– *predmetlilik tamoyili* – faoliyat aniq predmetga (metodik vazifa, dars loyihalash, ta'lim resursi yaratish) yo'naltirilgan;
– *vositachilik tamoyili* – faoliyat maxsus vositalar (texnologiyalar, usullar, elektron resurslar) yordamida amalga oshiriladi;
– *interiorizatsiya tamoyili* – tashqi (moddiy) harakatlar asta-sekin ichki (aqliy) harakatlarga aylanadi; dastlab nazorat ostida bajariladigan metodik operatsiyalar keyinchalik avtomatlashadi[^8].

*3. Kompetensiyaviy yondashuv* (I.A.Zimnyaya, A.V.Xutorskoy, E.F.Zeer, V.D.Shadrikov). Bu yondashuv ta'lim natijasini bilimlar to'plami sifatida emas, balki real vaziyatlarda muammolarni hal etish qobiliyati (kompetensiya) sifatida belgilaydi[^9]. Yondashuv tamoyillari:

– *natijaga yo'nalganlik* – ta'limning aniq, o'lchanadigan natijalari (kompetensiyalar) oldindan belgilangan;
– *integrativlik* – kompetensiya bilim, ko'nikma, tajriba va shaxsiy sifatlarning yaxlit birligini ifodalaydi;
– *kontekstuallik* – kompetensiyalar real pedagogik vaziyatlarda, real muammolarni hal etish jarayonida namoyon bo'ladi va shakllanadi;
– *darajama-daraja rivojlanish* – kompetensiyalar past darajadan yuqoriga qarab bosqichma-bosqich rivojlanadi[^10].

*4. Texnologik yondashuv* (V.P.Bespalko, M.V.Klarin, G.K.Selevko, V.M.Monaxov). Texnologik yondashuv ta'lim jarayonini ilmiy asoslangan, takrorlanadigan, kafolatli natija beruvchi texnologiya sifatida loyihalashni nazarda tutadi[^11]. Yondashuv tamoyillari:

– *diagnostiklik* – maqsadlar diagnostik (o'lchanadigan, kuzatiladigan) shaklda ifodalangan;
– *takrorlanuvchilik* – texnologiya boshqa sharoitlarda, boshqa guruhlar bilan ham qo'llanilishi mumkin;
– *kafolatlilik* – texnologiya belgilangan natijaga erishishni ma'lum darajada kafolatlaydi;
– *algoritmiklik* – ta'lim jarayoni aniq ketma-ket bosqichlar va protseduralardan iborat;
– *boshqaruvchanlik* – jarayonni doimiy monitoring qilish, natijalarni baholash va korrektsiya kiritish mumkin[^12].

*5. Shaxsga yo'naltirilgan yondashuv* (I.S.Yakimanskaya, V.V.Serikov, E.V.Bondarevskaya). Bu yondashuv talabaning individual xususiyatlarini (qobiliyatlar, tajriba, qiziqishlar, o'rganish uslubi, motivatsiya darajasi) hisobga olish zaruriyatini ilmiy asoslaydi[^13]. Yondashuv tamoyillari:

– *individualizatsiya* – har bir talabaning o'ziga xos psixologik, intellektual va shaxsiy xususiyatlari hisobga olinadi;
– *sub'ektlilik* – talaba o'z ta'lim jarayonining sub'ekti sifatida qaraladi, uning qaror qabul qilish huquqi tan olinadi;
– *tanlash erkinligi* – talabaga ma'lum darajada tanlash imkoniyati (loyiha mavzusi, usullar, baholash shakli) beriladi;
– *ijobiy muhit* – xavfsiz, qo'llab-quvvatlovchi, konstruktiv ta'lim muhiti yaratiladi[^14].



**Modelning tarkibiy tuzilmasi.** Ishlab chiqilgan model o'zaro bog'langan to'rt asosiy blokdan iborat: maqsadli blok, mazmuniy blok, texnologik blok va natija-baholovchi blok. Quyida har bir blokning mazmuni batafsil tavsiflanadi.

**I. MAQSADLI BLOK**

Maqsadli blok modelning boshqaruvchi, yo'naltiruvchi komponenti bo'lib, rivojlantirish jarayonining umumiy va xususiy maqsadlarini, kutilayotgan natijalarini aniq diagnostik shaklda belgilaydi.

*Umumiy maqsad:* bo'lajak informatika o'qituvchilarining metodik tayyorgarligini past (reproduktiv) darajadan yuqori (kreativ) darajaga bosqichma-bosqich ko'tarish, bunda metodik tayyorgarlikning barcha to'rt komponenti (motivatsion-qadriyatli, kognitiv, operatsion-faoliyatli, refleksiv-baholovchi) yaxlit tizim sifatida rivojlantiriladi[^15].

*Xususiy maqsadlar (komponentlar bo'yicha):*

Motivatsion-qadriyatli komponent bo'yicha:
– informatika o'qitishga barqaror ichki motivatsiyani shakllantirish;
– pedagogik qadriyatlar tizimini anglash va qabul qilish;
– metodik ijodkorlikka, innovatsiyalarga intilishni rag'batlantirish;
– uzluksiz kasbiy rivojlanish (CPD) ehtiyojini shakllantirish;
– informatika ta'limining ijtimoiy ahamiyatini anglash[^16].

Kognitiv komponent bo'yicha:
– informatika o'qitish metodikasining nazariy asoslarini chuqur va tizimli o'zlashtirish;
– zamonaviy pedagogik texnologiyalar (loyihaviy, muammoli, interaktiv, o'yinli ta'lim) haqida tizimli bilimlarni egallash;
– ta'lim maqsadlarini Blum taksonomiyasi asosida aniqlash bilimi;
– baholash nazariyasi va amaliyoti (formativ, summativ, diagnostik) bilimlarini egallash;
– informatika ta'limidagi zamonaviy tendensiyalar va innovatsiyalardan xabardor bo'lish[^17].

Operatsion-faoliyatli komponent bo'yicha:
– informatika darslarini mustaqil loyihalash ko'nikmalarini shakllantirish;
– turli pedagogik texnologiyalarni maqsadga muvofiq tanlash va qo'llash malakalarini rivojlantirish;
– elektron ta'lim resurslari (ETR) yaratish ko'nikmalarini egallash;
– o'quvchilar bilim va ko'nikmalarini turli usullar bilan samarali baholash malakalarini shakllantirish;
– ta'lim jarayonini differensiatsiya va individualizatsiya qilish ko'nikmalarini rivojlantirish[^18].

Refleksiv-baholovchi komponent bo'yicha:
– pedagogik refleksiya ko'nikmalarini rivojlantirish (o'z darslarini tahlil qilish);
– o'z metodik faoliyatini ob'ektiv baholash malakalarini shakllantirish;
– kamchiliklar ustida ishlash va uzluksiz takomillashtirish ko'nikmalarini egallash;
– ilmiy-metodik izlanish olib borish qobiliyatini rivojlantirish;
– hamkasblar tajribasini o'rganish va o'z amaliyotiga ijodiy tatbiq etish[^19].

*Kutilayotgan natija:* talabalarning metodik tayyorgarlik darajasi sezilarli oshishi – o'rta va yuqori darajadagi talabalar ulushining kamida 65% ga yetishi (I bobdagi aniqlash tahlili bu ko'rsatkichning hozir 47% atrofida ekanligini ko'rsatgan).



**II. MAZMUNIY BLOK**

Mazmuniy blok metodik tayyorgarlikni rivojlantirish uchun o'zlashtirilishi zarur bo'lgan bilim, ko'nikma va malakalarning mazmunini belgilaydi. Mazmun olti o'quv moduliga taqsimlangan bo'lib, har bir modul metodik tayyorgarlikning ma'lum jihatlarini rivojlantirishga qaratilgan[^20].

*1-modul: "Informatika o'qitish metodikasining nazariy asoslari"* (bazaviy modul)

Modul mazmuni:
– informatika fanining ta'lim tizimidagi o'rni, maqsad va vazifalari;
– informatika o'quv dasturlarining tuzilmasi (boshlang'ich, asosiy, o'rta ta'lim);
– informatika o'qitishning umumdidaktik va xususiy tamoyillari;
– ta'lim maqsadlarini aniqlash metodikasi (B.Blum taksonomiyasi, SMART maqsadlar);
– informatika dars turlari (yangi mavzu, amaliy, laboratoriya, nazorat, aralash) va ularning xususiyatlari;
– o'qitish usullari va ularning informatika darslarida qo'llanilishi;
– informatika ta'limining tarixiy rivojlanishi va zamonaviy tendensiyalari[^21].

*2-modul: "Zamonaviy pedagogik texnologiyalar informatika ta'limida"*

Modul mazmuni:
– pedagogik texnologiya tushunchasi va uning asosiy xususiyatlari;
– interaktiv o'qitish texnologiyalari (munozara, aqliy hujum, rolli o'yin, klaster);
– muammoli o'qitish texnologiyasi (problem-based learning – PBL);
– loyihaviy ta'lim texnologiyasi (project-based learning);
– "teskari sinf" (flipped classroom) texnologiyasi;
– gamifikatsiya elementlari ta'limda (game-based learning);
– STEAM/STEM ta'lim yondashuvi va uning informatika bilan integratsiyasi;
– differensial va individual ta'lim texnologiyalari;
– hamkorlikda o'qitish (collaborative learning) texnologiyasi[^22].

*3-modul: "Informatika darsini loyihalash texnologiyasi"* (amaliy modul)

Modul mazmuni:
– dars loyihalashning umumiy algoritmi va tamoyillari;
– ta'lim maqsadlari, mazmuni, usullari va vositalarining muvofiqligini ta'minlash;
– dars bosqichlarini loyihalash (motivatsiya yaratish, yangi material taqdim etish, mustahkamlash, baholash);
– informatika darsida vaqtni samarali boshqarish;
– differensial topshiriqlar loyihalash (har xil daraja uchun);
– sinf jamoasini boshqarish va o'quv muhitini tashkil etish;
– darsni tahlil qilish mezonlari va o'z-o'zini baholash metodikasi[^23].

*4-modul: "Elektron ta'lim resurslari yaratish va qo'llash"*

Modul mazmuni:
– elektron ta'lim resurslari (ETR) turlari, klassifikatsiyasi va sifat mezonlari;
– multimediyali o'quv materiallar yaratish (taqdimotlar, infografikalar, interaktiv sxemalar);
– video-darslar yaratish texnologiyasi (rejalashtirish, yozuv, montaj, tarqatish);
– interaktiv topshiriqlar yaratish vositalari (H5P, LearningApps, Kahoot!, Quizlet);
– onlayn kurslar yaratish metodikasi (Moodle, Google Classroom, Canvas);
– R.Mayerning multimedia o'qitish tamoyillari va ularning amaliy qo'llanilishi;
– mualliflik huquqi va ochiq ta'lim resurslari (OER) masalalari[^24].

*5-modul: "O'quvchilar bilimini baholash zamonaviy metodikasi"*

Modul mazmuni:
– baholashning zamonaviy yondashuvlari (formativ, summativ, diagnostik, ipsativ baholash);
– rubrikalar (baholash mezonlari jadvali) ishlab chiqish metodikasi;
– test topshiriqlari yaratish (ochiq, yopiq, mos qo'yish, tartibga keltirish shakllari);
– portfolio baholash metodikasi;
– o'z-o'zini baholash va tengdoshlarni baholash (peer assessment);
– raqamli baholash vositalari va ularning imkoniyatlari;
– baholash natijalarini tahlil qilish va pedagogik qarorlar qabul qilish[^25].

*6-modul: "Kasbiy rivojlanish va pedagogik refleksiya"*

Modul mazmuni:
– pedagogik refleksiya: mohiyati, turlari va amaliyoti;
– metodik portfolio yaratish va yuritish metodikasi;
– ilmiy-metodik maqola va ma'ruza tayyorlash asoslari;
– professional hamjamiyatlarga qo'shilish va tajriba almashish;
– doimiy kasbiy rivojlanish (CPD) rejasini tuzish va amalga oshirish;
– mentorlik va koaching: mohiyati va amaliyoti;
– innovatsion pedagogik tajribani o'rganish va tarqatish usullari[^26].



**III. TEXNOLOGIK BLOK**

Texnologik blok rivojlantirish jarayonining shakllari, usullari, vositalari va bosqichlarini belgilaydi. Bu blok modelning "qanday qilib?" savoliga javob beradi – ya'ni maqsadli va mazmuniy bloklarda belgilangan narsalarga qanday erishish mumkinligini ko'rsatadi.

*Bosqichlar tuzilmasi:* Model metodik tayyorgarlikni rivojlantirishning uch asosiy bosqichini belgilaydi. Har bir bosqich ma'lum muddat davomida amalga oshiriladi va o'ziga xos maqsad, mazmun, usullar va kutilayotgan natijalarga ega[^27].

**I bosqich – Asosiy-reproduktiv** (1-2 semestrlar, taxminan 32 hafta)

Bosqichning maqsadi: informatika o'qitish metodikasining nazariy asoslarini o'zlashtirish, boshlang'ich metodik ko'nikmalarni shakllantirish, metodik faoliyatga ijobiy munosabat va motivatsiyani shakllantirish.

Bosqichda amalga oshiriladigan asosiy faoliyat turlari:
– ma'ruzalar va seminarlar orqali nazariy bilimlarni tizimli o'zlashtirish;
– namunaviy dars ishlanmalarini o'rganish, tahlil qilish va muhokama qilish;
– tayyor shablonlar va algoritmlar asosida dars rejasi tuzishni mashq qilish;
– tajribali informatika o'qituvchilari darslarini kuzatish va tahlil qilish;
– oddiy elektron taqdimotlar va o'quv materiallar yaratish;
– informatika o'qitish metodikasi bo'yicha adabiyotlarni o'rganish.

Bosqichning kutilayotgan natijasi: talaba informatika o'qitish metodikasining asosiy tushunchalar tizimini biladi va tushunadi, tayyor namunalar asosida dars rejasi tuza oladi, namunaviy darslarni mezonlar bo'yicha tahlil qila oladi, oddiy elektron taqdimotlar yarata oladi[^28].

**II bosqich – Rivojlantiruvchi-produktiv** (3-4 semestrlar, taxminan 32 hafta)

Bosqichning maqsadi: mustaqil metodik qarorlar qabul qilish ko'nikmalarini rivojlantirish, zamonaviy pedagogik texnologiyalarni informatika darslarida qo'llash malakalarini shakllantirish, interaktiv elektron ta'lim resurslarini yaratish ko'nikmalarini egallash.

Bosqichda amalga oshiriladigan asosiy faoliyat turlari:
– mustaqil dars loyihalash va mikroo'qitish (micro-teaching) mashg'ulotlari;
– turli pedagogik texnologiyalarni sinab ko'rish va ularning samaradorligini baholash;
– pedagogik vaziyatlarni tahlil qilish (case-study);
– peer-teaching (tengdoshlarni o'qitish) mashg'ulotlari;
– interaktiv elektron ta'lim resurslari (H5P, video-dars, onlayn test) yaratish;
– pedagogik amaliyotning birinchi (tanishuv) bosqichi[^29].

Bosqichning kutilayotgan natijasi: talaba informatika darslarini mustaqil loyihalay oladi, turli pedagogik texnologiyalarni maqsadga muvofiq tanlay oladi va qo'llay oladi, interaktiv elektron materiallar yarata oladi, pedagogik vaziyatlarni tahlil qilib yechim taklif eta oladi.

**III bosqich – Ijodiy-kreativ** (5-6 semestrlar, taxminan 32 hafta)

Bosqichning maqsadi: ijodiy metodik faoliyat tajribasini hosil qilish, innovatsion metodik yechimlar yaratish, murakkab elektron ta'lim resurslarini ishlab chiqish ko'nikmalarini shakllantirish, ilmiy-metodik izlanish olib borish qobiliyatini rivojlantirish.

Bosqichda amalga oshiriladigan asosiy faoliyat turlari:
– innovatsion informatika darslarini loyihalash va o'tkazish;
– elektron ta'lim kurslari (onlayn kurslar, video-darslar seriyasi) yaratish;
– metodik loyihalarni amalga oshirish;
– pedagogik amaliyotning asosiy (ikkinchi) bosqichi;
– mini-tadqiqotlar (action research) olib borish;
– metodik portfolio yakunlash va taqdim etish;
– ilmiy-amaliy konferensiyalarda ishtirok etish va ma'ruzalar o'qish[^30].

Bosqichning kutilayotgan natijasi: talaba innovatsion metodik yechimlar yarata oladi, murakkab elektron ta'lim resurslarini mustaqil ishlab chiqa oladi, ilmiy-metodik izlanish olib bora oladi, o'z metodik faoliyatini chuqur va ob'ektiv tahlil qilib takomillashtira oladi.



*Ta'lim shakllari (bosqichlar bo'yicha taqsimoti):*

| Ta'lim shakli | I bosqich | II bosqich | III bosqich |
|---------------|-----------|------------|-------------|
| Ma'ruza (muammoli, interaktiv) | 40% | 20% | 10% |
| Seminar-muhokama | 20% | 15% | 10% |
| Amaliy mashg'ulot | 20% | 30% | 25% |
| Laboratoriya ishi | 10% | 15% | 15% |
| Pedagogik amaliyot | 0% | 10% | 25% |
| Mustaqil ta'lim | 10% | 10% | 15% |

Jadvaldan ko'rinib turibdiki, bosqichlar o'tgan sari ma'ruza ulushi kamayib (40% → 10%), amaliy mashg'ulot va pedagogik amaliyot ulushi ortib boradi (20% → 25% va 0% → 25%). Bu talabaning faollik va mustaqillik darajasining bosqichma-bosqich oshishini ta'minlaydi – scaffolding tamoyiliga mos[^31].

*Ta'lim usullari (bosqichlar bo'yicha):*

I bosqich asosiy usullari: muammoli ma'ruza, seminar-muhokama, namunaviy darslarni video-tahlil qilish, algoritmik ko'rsatmalar bo'yicha ishlash (scaffolding), tayyor shablonlarni to'ldirish va moslashtirish, ilmiy adabiyotlar bilan ishlash.

II bosqich asosiy usullari: mikroo'qitish (micro-teaching), pedagogik vaziyatlarni tahlil qilish (case-study), tengdoshlarni o'qitish (peer-teaching), loyihaviy vazifalar, pedagogik simulyatsiya, "teskari sinf" (flipped classroom) formati, guruhli munozaralar.

III bosqich asosiy usullari: metodik loyihalar (project-based learning), pedagogik mini-tadqiqot (action research), design thinking metodi, refleksiv portfolio, ilmiy maqola yozish, konferensiya ma'ruzasi tayyorlash, innovatsion dars ishlanmalarini yaratish va taqdim etish[^32].

*Ta'lim vositalari:*
– an'anaviy vositalar: darslik, o'quv qo'llanma, metodik ko'rsatma, namunaviy dars ishlanmalar;
– elektron vositalar: LMS platforma (Moodle), video-materiallar kutubxonasi, interaktiv topshiriqlar;
– simulyatsiya vositalari: virtual metodik laboratoriya, dars loyihalash simulyatori, pedagogik vaziyatlar simulyatori;
– kommunikatsiya vositalari: forum, chat, video-konferensiya, wiki;
– baholash vositalari: onlayn diagnostik testlar, rubrikalar tizimi, elektron portfolio, peer-assessment moduli[^33].

**IV. NATIJA-BAHOLOVCHI BLOK**

Natija-baholovchi blok rivojlantirish jarayonining samaradorligini diagnostika qilish, talabalar rivojlanishini kuzatish (monitoring) va zarur korrektsiyalarni kiritish mexanizmlarini belgilaydi[^34].

*Baholash mezonlari va ko'rsatkichlari:*

Har bir komponent bo'yicha metodik tayyorgarlik darajasi quyidagi mezonlar asosida baholanadi (har bir ko'rsatkich 0-10 ball):

Motivatsion-qadriyatli komponent (4 ko'rsatkich):
– ichki motivatsiya darajasi (motivatsiya testi);
– kasbiy qadriyatlar shakllanganligi (anketa);
– metodik faoliyatga ijobiy munosabat (kuzatish);
– kasbiy rivojlanishga intilish (suhbat, portfolio)[^35].

Kognitiv komponent (4 ko'rsatkich):
– informatika o'qitish metodikasi bo'yicha bilimlar (test);
– zamonaviy pedagogik texnologiyalar haqida bilim (test);
– baholash metodikasi bilimi (test);
– zamonaviy tendensiyalar va innovatsiyalardan xabardorlik (anketa).

Operatsion-faoliyatli komponent (4 ko'rsatkich):
– dars loyihalash ko'nikmalari (amaliy topshiriq + ekspert baholash);
– pedagogik texnologiyalarni qo'llash malakalari (amaliy topshiriq);
– ETR yaratish ko'nikmalari (loyiha + ekspert baholash);
– baholash ko'nikmalari (amaliy topshiriq).

Refleksiv-baholovchi komponent (4 ko'rsatkich):
– dars tahlili ko'nikmalari (yozma tahlil);
– o'z-o'zini baholash qobiliyati (anketa + portfolio);
– kasbiy rivojlanish rejasi (hujjat tahlili);
– ilmiy-metodik izlanish ko'nikmalari (mini-tadqiqot)[^36].

Umumiy ball: 160 ball (16 ko'rsatkich × 10 ball). Darajalar:
– past daraja (reproduktiv): 0-53 ball;
– o'rta daraja (produktiv): 54-106 ball;
– yuqori daraja (kreativ): 107-160 ball.

*Monitoring mexanizmi:*

Model doimiy monitoring va korrektsiya mexanizmini o'z ichiga oladi:
– har bir bosqich boshida kirish diagnostikasi (pre-test);
– bosqich davomida formativ (oraliq) baholash – muntazam topshiriqlar va teskari aloqa;
– har bir bosqich oxirida chiqish diagnostikasi (post-test);
– talaba portfoliosini muntazam ko'rib chiqish (semestrda kamida 2 marta);
– talaba bilan individual suhbatlar va konsultatsiyalar;
– pedagogik amaliyot davrida kuzatish va ekspert baholash[^37].

Monitoring natijalariga ko'ra kerakli korrektsiyalar kiritiladi:
– individual ta'lim yo'nalishini (trajectory) moslashtirish;
– qo'shimcha topshiriqlar yoki materiallar taqdim etish;
– o'rganish sur'atini o'zgartirish (tezlashtirish yoki sekinlashtirish);
– qo'shimcha konsultatsiya, mentorlik yoki koaching ta'minlash.



**Modelning tamoyillari.** Ishlab chiqilgan model quyidagi sakkizta asosiy tamoyilga asoslanadi:

1. *Tizimlilik tamoyili* – modelning barcha komponentlari o'zaro bog'langan yaxlit tizimni tashkil etadi. Biror komponentning o'zgarishi boshqa barcha komponentlarga ta'sir ko'rsatadi.

2. *Izchillik tamoyili* – rivojlantirish jarayoni oddiydan murakkabga, reproduktivdan kreativga qarab qat'iy ketma-ketlikda bosqichma-bosqich amalga oshiriladi. Har bir keyingi bosqich oldingi bosqich natijalariga tayanadi.

3. *Faollik tamoyili* – talaba ta'lim jarayonining faol ishtirokchisi sifatida qaraladi. Metodik kompetensiyalar faqat faol, mustaqil metodik faoliyat jarayonida shakllanadi.

4. *Moslashuvchanlik tamoyili* – model talabalarning individual xususiyatlariga moslashtiriladi. Individual ta'lim yo'nalishi (learning trajectory) imkoniyati yaratiladi.

5. *Integrativlik tamoyili* – nazariy bilimlar va amaliy ko'nikmalar, fan mazmuni bilimi va pedagogik bilim, individual va guruhli faoliyat o'zaro integratsiyalanadi (TPACK modeli asosida).

6. *Texnologiklik tamoyili* – rivojlantirish jarayoni aniq algoritmlar, protseduralar va vositalar asosida amalga oshiriladi. Jarayon takrorlanadigan va boshqariladigan.

7. *Refleksivlik tamoyili* – talaba o'z metodik faoliyatini doimiy tahlil qilish va takomillashtirish madaniyatini egallaydi. Refleksiya jarayonning ajralmas tarkibiy qismi.

8. *Ochiqlik tamoyili* – model tashqi muhit o'zgarishlariga (yangi texnologiyalar, yangi ta'lim standartlari, jamiyat talablari) moslashish imkoniyatiga ega[^38].

**Modelning o'ziga xos xususiyatlari.** Ishlab chiqilgan model mavjud pedagogik modellardan quyidagi jihatlari bilan farqlanadi:

1. *Yaxlitlik.* Model metodik tayyorgarlikning barcha to'rt komponentini bir vaqtda va uyg'un holda rivojlantirishga qaratilgan. Ko'pchilik mavjud yondashuvlar faqat alohida komponentlarga (masalan, faqat bilim yoki faqat amaliy ko'nikmalar) e'tibor qaratadi, bu esa fragmentar natijaga olib keladi. Bizning modelimiz esa yaxlit tizimli rivojlanishni ta'minlaydi[^39].

2. *Informatikaga ixtisoslashganlik.* Model informatika fanining o'ziga xos pedagogik-didaktik xususiyatlarini – fan mazmunining tez yangilanishi, texnik vositalar bilan uzviy bog'liqlik, nazariya va amaliyotning uzviy birligi, fanlararo integrativ xarakter – to'liq hisobga oladi. U umumiy pedagogik modellardan farqli o'laroq, aynan informatika o'qituvchisi uchun maxsus mo'ljallangan[^40].

3. *Texnologik ta'minlanganlik.* Model elektron-metodik ta'minot (Moodle LMS platformasi, virtual laboratoriya, monitoring tizimi) bilan to'liq integratsiyalangan. Bu zamonaviy ta'limning raqamlashtirish talablariga javob beradi va ta'lim jarayonining samaradorligini oshiradi.

4. *Empirik asoslanganlik.* Model aniqlash tajriba-sinovi natijalariga (talabalar va o'qituvchilar ishtirokida olib borilgan tadqiqot natijalari, o'quv rejalari va fan dasturlari tahlili) asoslangan. Mavjud muammolar va ehtiyojlar modelning mazmun va tuzilmasini belgilashda to'liq hisobga olingan.

5. *Moslashuvchanlik va universallik.* Model qat'iy retsept emas, balki moslashtirilishi mumkin bo'lgan ilmiy ramka (framework) xarakteriga ega. U turli oliy ta'lim muassasalarida, turli sharoitlarda qo'llanilishi va mahalliy ehtiyojlarga moslashtirilishi mumkin[^41].

**Modelning funksional mexanizmi.** Model quyidagi tsiklik funksional mexanizm asosida ishlaydi:

*1-qadam: Kirish diagnostikasi* – talabaning hozirgi metodik tayyorgarlik darajasini aniqlash (kirish testi, anketa, suhbat);
*2-qadam: Individual maqsad qo'yish* – diagnostika natijalariga ko'ra har bir talaba uchun individual maqsadlar belgilash;
*3-qadam: Mazmun va usullar tanlash* – maqsadga muvofiq o'quv materiallar, vazifalar va usullar tanlash;
*4-qadam: Ta'lim jarayonini tashkil etish* – tanlangan texnologiya orqali ta'lim faoliyatini amalga oshirish;
*5-qadam: Formativ monitoring* – jarayon davomida talaba rivojlanishini muntazam kuzatish;
*6-qadam: Bosqich yakuniy baholash* – bosqich oxirida erishilgan natijalarni mezonlar bo'yicha baholash;
*7-qadam: Korrektsiya* – natijalar asosida kerakli o'zgartirishlar kiritish (individual yo'nalishni moslashtirish);
*8-qadam: Yangi tsikl* – keyingi bosqichga o'tish yoki joriy bosqichni takrorlash[^42].

Bu tsiklik jarayon "spiral" shaklida amalga oshiriladi – har bir yangi tsiklda talaba oldingi natijalar asosida yanada yuqori maqsadlar sari harakatlanadi. Spiral tuzilma shaxsning cheksiz rivojlanish imkoniyatini aks ettiradi.

**Xulosa.** Ushbu bo'limda bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish modeli ishlab chiqildi. Model tizimli, faoliyatga yo'naltirilgan, kompetensiyaviy, texnologik va shaxsga yo'naltirilgan yondashuvlarning integratsiyasiga asoslanadi. U to'rt blok (maqsadli, mazmuniy, texnologik, natija-baholovchi) dan iborat bo'lib, uch bosqichli (asosiy-reproduktiv, rivojlantiruvchi-produktiv, ijodiy-kreativ) rivojlanish jarayonini nazarda tutadi. Model sakkizta asosiy tamoyilga (tizimlilik, izchillik, faollik, moslashuvchanlik, integrativlik, texnologiklik, refleksivlik, ochiqlik) asoslanadi va tsiklik funksional mexanizm orqali ishlaydi.

---



## 2.2. Бўлажак информатика ўқитувчиларини методик тайёргарлигини ривожлантириш технологияси ва методикаси

Oldingi bo'limda ishlab chiqilgan model asosida bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish texnologiyasi va bosqichma-bosqich metodikasi yaratildi. Ushbu bo'limda texnologiyaning nazariy asoslari, har bir bosqichning batafsil tavsifi, qo'llaniladigan usullar va ularning metodik asoslari yoritiladi.

**Pedagogik texnologiya tushunchasi va uning mohiyati.** "Pedagogik texnologiya" tushunchasi pedagogika fanida turlicha talqin etiladi. V.P.Bespalko pedagogik texnologiyani "ta'lim jarayonini loyihalash va amalga oshirishning ilmiy asoslangan tizimi bo'lib, u oldindan belgilangan natijaga kafolatli erishishni ta'minlaydi" deb ta'riflaydi[^43]. Bespalko ta'kidlashicha, haqiqiy pedagogik texnologiya ikki fundamental talabga javob berishi kerak: birinchidan, maqsad diagnostik shaklda (o'lchanadigan, kuzatiladigan) ifodalangan bo'lishi; ikkinchidan, natijaga erishish kafolatli (takrorlanadigan) bo'lishi kerak.

G.K.Selevko pedagogik texnologiya tuzilmasining uchta aspektini ajratadi[^44]: a) ilmiy aspekt – texnologiyaning nazariy asoslari, qo'llangan yondashuvlar va tamoyillar; b) protsessual-tavsifly aspekt – texnologiyaning algoritmik tavsifi, bosqichlar, protseduralar, usullar; v) protsessual-amaliy aspekt – real ta'lim jarayonida texnologiyaning qo'llanilishi, o'qituvchi va talabaning faoliyati.

V.M.Monaxov pedagogik texnologiyani loyihalashning beshta bosqichini belgilagan[^45]: 1) maqsadni diagnostik shaklda aniqlash; 2) diagnostika instrumentariyasini loyihalash; 3) ta'lim jarayonini loyihalash (mazmun, usullar, vositalar); 4) korrektsiya mexanizmini ishlab chiqish; 5) natijani baholash tizimini aniqlash. Biz ham o'z texnologiyamizni ishlab chiqishda ushbu bosqichlarga izchil amal qildik.

M.V.Klarin ta'limni texnologik loyihalash g'oyasini rivojlantirib, texnologik yondashuvning an'anaviy yondashuvdan tubdan farqini ko'rsatgan[^46]: an'anaviy yondashuvda natija noaniq ("bilim berish", "ko'nikma shakllantirish"), texnologik yondashuvda esa natija aniq, o'lchanadigan, diagnostik shaklda ifodalangan. An'anaviy yondashuvda jarayon o'qituvchining intuitsiyasiga bog'liq, texnologik yondashuvda esa u ilmiy asoslangan algoritmlar va protseduralar asosida boshqariladi.

**Ishlab chiqilgan texnologiyaning umumiy xarakteristikasi.** Ishlab chiqilgan texnologiya quyidagi umumiy xarakteristikalarga ega:

*Nomi:* Bo'lajak informatika o'qituvchilarini metodik tayyorgarligini rivojlantirish texnologiyasi (qisqacha – MTRT).

*Umumiy maqsadi:* Bo'lajak informatika o'qituvchilarining metodik tayyorgarligini past (reproduktiv) darajadan yuqori (kreativ) darajaga bosqichma-bosqich ko'tarish.

*Nazariy asoslari:* Tizimli yondashuv, faoliyat nazariyasi, kompetensiyaviy yondashuv, TPACK modeli (P.Mishra, M.Koehler), scaffolding nazariyasi (J.Bruner), refleksiv ta'lim nazariyasi (D.Shon), tajriba orqali o'qitish modeli (D.Kolb).

*Tuzilmasi:* Uch bosqichli – asosiy-reproduktiv, rivojlantiruvchi-produktiv, ijodiy-kreativ.

*Umumiy davomiyligi:* 3 o'quv yili (6 semestr), har bir bosqich – 2 semestr (taxminan 32 hafta).

*Asosiy usullari:* Muammoli ma'ruza, mikroo'qitish, kkeys-stadi, loyihaviy ta'lim, design thinking, peer-teaching, pedagogik simulyatsiya, refleksiv amaliyot.

*Asosiy vositalari:* Moodle LMS platforma, virtual metodik laboratoriya, video-materiallar kutubxonasi, interaktiv topshiriqlar, elektron portfolio tizimi.

*Natija ko'rsatkichi:* Metodik tayyorgarlikning o'rta va yuqori darajasidagi talabalar ulushi kamida 65% ga yetishi[^47].



**I BOSQICH: ASOSIY-REPRODUKTIV (1-2 semestrlar) – BATAFSIL METODIKA**

I bosqichning didaktik maqsadi – talabalarning informatika o'qitish metodikasi sohasidagi bazaviy bilimlar tizimini shakllantirish va oddiy metodik operatsiyalarni bajarish ko'nikmalarini rivojlantirishdir. Bu bosqichda talaba metodik faoliyatning "grammatikasi"ni o'rganadi – tushunchalar, tamoyillar, algoritmlar, namunalar bilan tanishadi[^48].

P.Ya.Galperinning aqliy harakatlarni bosqichma-bosqich shakllantirish nazariyasiga ko'ra, bu bosqich "orientirovka asosini shakllantirish" va "moddiy harakatlar" bosqichlariga mos keladi – talabaga harakatning aniq algoritmi beriladi va u shu algoritmga amal qilib, tashqi nazorat va qo'llab-quvvatlash ostida ishlaydi[^49].

*Bosqichda qo'llaniladigan asosiy usullar va ularning batafsil metodikasi:*

**1. Muammoli ma'ruza (Problem Lecture).** An'anaviy informatsion ma'ruzadan farqli o'laroq, muammoli ma'ruzada o'qituvchi materialning faqat tayyor xulosalarini taqdim etmaydi, balki muammoli vaziyatlar yaratish orqali talabalarni fikrlashga, savollar qo'yishga, yechimlar izlashga undaydi[^50].

Muammoli ma'ruza metodikasi:

*Tayyorlash bosqichi:* O'qituvchi ma'ruza mavzusi bo'yicha muammoli vaziyat(lar) tayyorlaydi. Muammoli vaziyat real pedagogik amaliyotdan olingan bo'lishi lozim. Masalan, "Informatika darsida 30 o'quvchi bor, 15 ta kompyuter. Dars mavzusi – 'Siklik algoritmlar'. Qanday qilib barcha o'quvchilarning faol ishtirokini ta'minlash mumkin?" Bu muammo differensial ta'lim usullarini o'rganishga tabiiy motivatsiya yaratadi.

*O'tkazish algoritmmi:*
1) Muammoli vaziyatni taqdim etish (3-5 daqiqa) – o'qituvchi vaziyatni tavsiflaydi va asosiy savolni qo'yadi;
2) Talabalardan yechim variantlarini so'rash (5-7 daqiqa) – talabalar o'z fikrlarini bildiradilar (individual yoki juftlikda);
3) Nazariy materialni taqdim etish (25-30 daqiqa) – o'qituvchi muammo bilan bog'liq nazariy bilimlarni tizimli taqdim etadi;
4) Muammoga qaytish (5-7 daqiqa) – olingan nazariy bilimlar asosida dastlabki muammoga yechim izlanadi;
5) Xulosalash va uyga vazifa (3-5 daqiqa) – asosiy xulosalar formulirovka qilinadi[^51].

Muammoli ma'ruzaning afzalliklari: talabalar motivatsiyasini oshiradi (muammo qiziqish uyg'otadi), o'rganish jarayonini mazmunli qiladi (bilim real muammoni hal etish uchun kerak), tanqidiy tafakkurni rivojlantiradi, ma'lumotni chuqurroq o'zlashtirishga yordam beradi.

I bosqichda har bir ma'ruza boshida 1-2 ta muammoli vaziyat ishlatiladi. Ma'ruzalar soni – 36 ta (haftada 2 tadan, 18 hafta x 2 semestr).

**2. Namunaviy darslarni video-tahlil qilish (Video Analysis of Model Lessons).** Bu usul talabalarni real darslarni kuzatish va ularni belgilangan mezonlar asosida tizimli tahlil qilish faoliyatiga jalb etadi[^52].

Video-tahlil metodikasi:

*Materiallar:* 25 ta namunaviy informatika darslari video-yozuvi (har biri 15-20 daqiqa qisqartirilgan versiya). Darslar turli mavzular (algoritmika, dasturlash, ma'lumotlar bazasi, kompyuter tarmog'i), turli sinf darajalari (5-11 sinf) va turli usullar (an'anaviy, loyihaviy, muammoli, o'yinli) bo'yicha tanlangan.

*Tahlil varaqasi:* Har bir talabaga dars tahlili varaqasi beriladi. Varaqada quyidagi mezonlar mavjud:
– dars maqsadlarining aniqligi va erishilganligi (1-5 ball);
– ta'lim usullarining maqsadga muvofiqligi (1-5 ball);
– vaqtni taqsimlashning optimalligi (1-5 ball);
– o'quvchilar faolligi va jalb etilganlik darajasi (1-5 ball);
– texnik vositalardan foydalanish samaradorligi (1-5 ball);
– differensial yondashuvning ta'minlanganligi (1-5 ball);
– o'qituvchining kommunikativ malakalari (1-5 ball);
– darsning umumiy samaradorligi (1-5 ball)[^53].

*Mashg'ulot algoritmi (90 daqiqa):*
1) Video-darsni ko'rish (15-20 daqiqa);
2) Individual tahlil yozish (15 daqiqa) – har bir talaba varaqani to'ldiradi;
3) Kichik guruhlarda (3-4 kishi) muhokama (15 daqiqa);
4) Guruhlar tahlilini taqdim etish (15-20 daqiqa);
5) O'qituvchining yakunlovchi sharhlari (10-15 daqiqa).

Semestr davomida 12 ta video-tahlil mashg'uloti o'tkaziladi (har 2 haftada 1 ta). Birinchi mashg'ulotlarda o'qituvchi tahlil namunasini ko'rsatadi (modeling), keyinroq talabalar tobora mustaqil tahlil qiladilar[^54].



**3. Scaffolding asosida dars loyihalash (Scaffolded Lesson Planning).** Scaffolding (tayanch) – bu J.Bruner tomonidan ishlab chiqilgan ta'lim yondashuvi bo'lib, unda o'quvchiga dastlab katta hajmda yordam ko'rsatiladi, so'ngra yordam hajmi asta-sekin kamaytiriladi va o'quvchi to'liq mustaqillikka o'tkaziladi[^55].

Dars loyihalash scaffolding tizimi to'rt darajadan iborat:

*1-daraja (to'liq scaffolding):* Talabaga to'liq to'ldirilgan namunaviy dars rejasi beriladi. U bu rejani o'rganadi, strukturasini tushunadi, so'ngra o'xshash mavzu uchun faqat ba'zi elementlarni (masalan, topshiriqlar yoki baholash usulini) o'zgartiradi. Talaba dars rejasining umumiy tuzilmasini, komponentlarini va ular o'rtasidagi mantiqiy bog'lanishlarni ko'radi va o'rganadi.

*2-daraja (qisman scaffolding):* Talabaga yarim to'ldirilgan shablon beriladi – unda dars maqsadlari va umumiy tuzilma ko'rsatilgan, biroq asosiy qismlar (usullar tanlash, topshiriqlar ishlab chiqish, vaqt taqsimlash) talaba tomonidan mustaqil to'ldirilishi kerak. Shu bilan birga, har bir bo'sh qismga yo'naltiruvchi savollar va tavsiyalar mavjud.

*3-daraja (minimal scaffolding):* Talabaga bo'sh shablon beriladi – faqat dars rejasining komponentlari ro'yxati ko'rsatilgan (mavzu, maqsadlar, jihozlar, dars bosqichlari, baholash). Talaba barcha qismlarni mustaqil to'ldiradi, yo'naltiruvchi savollar yo'q. Biroq shablon tuzilmasi va komponentlar ketma-ketligi berilib turibdi.

*4-daraja (mustaqil loyihalash):* Talaba hech qanday shablonsiz, to'liq mustaqil ravishda dars loyihalaydi. U o'zi tuzilmani belgilaydi, komponentlarni aniqlaydi, usullarni tanlaydi va asoslaydi. Bu daraja II bosqichga o'tishda (3-semestrda) boshlanadi[^56].

Scaffolding sur'ati individual – ba'zi talabalar tezroq mustaqillikka o'tadi, ba'zilari esa ko'proq vaqt talab etadi. O'qituvchi har bir talabaning tayyorgarlik darajasini kuzatib, scaffolding darajasini moslashtiradi.

I bosqichda talabalar asosan 1-2 darajada ishlashadi. Har bir talaba semestr davomida kamida 8 ta dars rejasi tuzadi (jami 16 ta ikkala semestr uchun). Dars rejalari o'qituvchi tomonidan baholanadi va konstruktiv teskari aloqa beriladi[^57].

*I bosqichning kutilayotgan natijalari:*
– talaba informatika o'qitish metodikasining asosiy tushunchalar tizimini biladi;
– ta'lim maqsadlarini Blum taksonomiyasi asosida aniqlash ko'nikmasiga ega;
– tayyor namunalar va shablonlar asosida dars rejasi tuza oladi;
– namunaviy darslarni mezonlar bo'yicha tahlil qila oladi;
– oddiy elektron taqdimotlar va o'quv materiallar yarata oladi;
– informatika o'qitishga ijobiy munosabat va boshlang'ich motivatsiya shakllangan.

*I bosqichni baholash vositalari:*
– nazariy bilimlar testi (40 savol, Blum taksonomiyasining birinchi 3 darajasi);
– dars rejasi tuzish amaliy topshirig'i (2-daraja scaffolding);
– dars tahlili yozma ishi (video-darsni tahlil qilish);
– oddiy elektron taqdimot yaratish;
– portfolio (I bosqich materiallari to'plami);
– o'z-o'zini baholash anketa[^58].



**II BOSQICH: RIVOJLANTIRUVCHI-PRODUKTIV (3-4 semestrlar) – BATAFSIL METODIKA**

II bosqichning didaktik maqsadi – talabalarning mustaqil metodik qarorlar qabul qilish ko'nikmalarini rivojlantirish, turli pedagogik texnologiyalarni informatika darslarida maqsadga muvofiq qo'llash malakalarini shakllantirish. Bu bosqichda talaba tayyor namunalar doirasidan chiqib, o'zi metodik yechimlar topishni o'rganadi[^59].

Galperinning nazariyasiga ko'ra, bu bosqich "tashqi nutq" va "ichki nutq" bosqichlariga mos keladi – talaba harakatlarini og'zaki tushuntira oladi (tengdoshlarga, o'qituvchiga), so'ngra ularni mustaqil aqliy rejada bajaradi. Vigotskiyning "yaqin rivojlanish zonasi" nuqtai-nazaridan, II bosqichda scaffolding darajasi sezilarli kamayadi va talaba tobora mustaqil ishlaydi[^60].

*Bosqichda qo'llaniladigan asosiy usullar va ularning batafsil metodikasi:*

**1. Mikroo'qitish (Micro-Teaching).** Mikroo'qitish – bu qisqa muddatli (10-15 daqiqalik) dars parchalarini kichik guruh (6-8 talaba) oldida o'tkazish va keyinchalik batafsil tahlil qilish usuli. Bu usul 1960-yillarda D.Allen va K.Ryan tomonidan Stanford universitetida ishlab chiqilgan va bugungi kunga qadar o'qituvchilar tayyorlashning eng samarali va ilmiy asoslangan usullaridan biri sifatida tan olingan[^61].

Mikroo'qitishning ilmiy asoslari: a) xavfsiz muhitda amaliyot – talaba kichik, tanish guruh oldida ishlaydi, xato qilish "xavfsiz"; b) aniq ko'nikmalarga fokus – bir mashg'ulotda 1-2 ta aniq ko'nikma mashq qilinadi; v) tezkor teskari aloqa – darsdan so'ng darhol tahlil va teskari aloqa; g) takroriy mashq – tavsiyalar asosida qayta o'tkazish imkoniyati; d) refleksiya – o'z faoliyatini video orqali ko'rish va tahlil qilish[^62].

*Mikroo'qitish jarayonining batafsil algoritmi:*

**Tayyorlash bosqichi (1 hafta oldin):**
– talabaga dars parchasi mavzusi beriladi (masalan: "While tsiklini tushuntirish", "Massivlarni saralash algoritmlari", "Ma'lumotlar bazasiga kirish");
– talaba 10-15 daqiqalik dars parchasi rejasini tayyorlaydi (maqsad, usul, materiallar, vaqt taqsimoti);
– zarur materiallar (taqdimot, topshiriqlar, dasturiy muhit) tayyorlanadi;
– talaba dars parchasida qaysi aniq ko'nikmani mashq qilmoqchi ekanligini belgilaydi (masalan: "tushuntirish malakasi" yoki "savol berish texnikasi" yoki "amaliy ishni tashkil etish").

**O'tkazish bosqichi (15 daqiqa):**
– talaba kichik guruh (6-8 nafar hamkurslar) oldida dars parchasini o'tkazadi;
– guruh a'zolari "o'quvchi" rolini bajaradilar (real o'quvchilar kabi savol beradilar, topshiriqlarni bajaradilar);
– dars video-kameraga (yoki smartfonga) yozib olinadi;
– kuzatuvchilar (boshqa talabalar) maxsus kuzatish varaqasini to'ldiradilar.

**Kuzatish varaqasi mezonlari:**
– ovoz balandligi va aniqligi (1-5);
– ko'z kontakti va tana tili (1-5);
– tushuntirish aniqligi va mantiqiyligi (1-5);
– savol berish texnikasi (1-5);
– vaqtdan foydalanish (1-5);
– o'quvchilarni jalb etish (1-5);
– texnik vositalardan foydalanish (1-5);
– umumiy taassurot (1-5)[^63].

**Tahlil bosqichi (20-25 daqiqa):**
1) Video-yozuvning muhim lahzalarini birga ko'rish (5 daqiqa);
2) O'tkazuvchi talabaning o'z-o'zini baholashi – "Nima yaxshi chiqdi? Nima yaxshi chiqmadi?" (3 daqiqa);
3) Kuzatuvchilar teskari aloqasi – har bir kuzatuvchi 1 ta ijobiy va 1 ta takomillashtirish tavsiyasini bildiradi (10 daqiqa);
4) O'qituvchining yakunlovchi sharhlari va aniq tavsiyalari (5-7 daqiqa).

**Teskari aloqa qoidalari (muhim!):**
– "sendvich" formati: ijobiy → tavsiya → ijobiy;
– aniq va xatti-harakatlarga yo'naltirilgan ("Siz savol berganingizda javobni kutmasdan o'zingiz aytdingiz" – aniq; "Yaxshi bo'lmadi" – noaniq);
– konstruktiv: kamchilikni ko'rsatib, muqobil variant taklif qilish;
– hurmatli va qo'llab-quvvatlovchi ton[^64].

**Qayta o'tkazish bosqichi (ixtiyoriy, lekin tavsiya etiladi):**
– talaba olingan tavsiyalar asosida dars parchasini qayta loyihalaydi;
– keyingi haftada yoki maxsus ajratilgan vaqtda qayta o'tkazadi;
– rivojlanish dinamikasi kuzatiladi (birinchi va ikkinchi versiya solishtiriladi).

Har bir talaba semestr davomida kamida 3 ta mikroo'qitish mashg'ulotini o'tkazadi va kamida 5 ta mashg'ulotni kuzatadi (jami yiliga 6 ta o'tkazadi, 10 ta kuzatadi). Mashg'ulotlar murakkablashuv tamoyiliga amal qiladi: birinchi mashg'ulotlarda oddiy ko'nikmalar (tushuntirish, savol berish), keyingilarida murakkab ko'nikmalar (differensial ta'lim, baholash, texnologiya qo'llash)[^65].



**2. Kkeys-stadi (Case Study Method).** Kkeys-stadi – bu real pedagogik vaziyatlarni tahlil qilish va ularga ilmiy asoslangan metodik yechimlar topish usuli. Bu usul Harvard Business School'da ishlab chiqilgan bo'lib, pedagogikada ham keng qo'llaniladi[^66].

Biz informatika o'qitish amaliyotidan olingan 48 ta pedagogik kkeys (case) ishlab chiqdik. Har bir kkeys quyidagi tuzilmaga ega: a) vaziyat tavsifi (1-2 sahifa) – kim, qachon, qayerda, nima bo'lgan; b) kontekst – maktab, sinf, o'qituvchi haqida qo'shimcha ma'lumot; v) asosiy muammo – hal etilishi kerak bo'lgan metodik muammo; g) muhokama savollari (3-5 ta); d) qo'shimcha materiallar (dars rejasi, o'quvchilar ishlari namunasi va h.k.)[^67].

*Kkeylar tematik klassifikatsiyasi:*
– dars loyihalash va o'tkazish bilan bog'liq kkeylar (12 ta) – masalan: "O'qituvchi yangi mavzuni tushuntiryapti, lekin 10 daqiqa qolganida hali yarmini ham tugatmagan. Nima qilish kerak?";
– o'quvchilar motivatsiyasi bilan bog'liq kkeylar (8 ta) – masalan: "9-sinf o'quvchilari dasturlash darslariga qiziqmayapti, chunki 'bu bizga kerak emas' deyishadi";
– texnik muammolar bilan bog'liq kkeylar (6 ta) – masalan: "Dars vaqtida server ishlamay qoldi, internet yo'q. 30 o'quvchi kutib turibdi";
– baholash bilan bog'liq kkeylar (8 ta) – masalan: "Talaba loyihani o'zi bajarmaganligiga shubha bor. Qanday qilib ob'ektiv baholash mumkin?";
– differensial ta'lim bilan bog'liq kkeylar (6 ta) – masalan: "Sinfda 5 ta o'quvchi allaqachon Python biladi, 20 tasi esa kompyuterni endigina o'rganmoqda";
– sinf boshqaruvi bilan bog'liq kkeylar (4 ta);
– ota-onalar bilan muloqot (4 ta)[^68].

*Kkeys-stadi mashg'ulotining batafsil algoritmi (90 daqiqa):*
1) Kkeys bilan individual tanishish (10 daqiqa) – talabalar kkeyni diqqat bilan o'qiydi;
2) Individual tahlil yozish (10 daqiqa) – har bir talaba o'z yechimini qisqacha yozadi;
3) Kichik guruhlarda (3-4 kishi) muhokama (20 daqiqa) – talabalar o'z yechimlarini solishtiradi va eng yaxshi variantni tanlaydi;
4) Guruhlar taqdimoti (20 daqiqa) – har bir guruh o'z yechimini taqdim etadi va asoslaydi;
5) Umumiy muhokama (15 daqiqa) – o'qituvchi moderatorlik qiladi, turli yondashuvlarni solishtiradi;
6) O'qituvchining yakunlovchi sharhlari (10 daqiqa) – ekspert fikri, qo'shimcha ma'lumotlar, nazariy asoslar;
7) Yozma refleksiya (5 daqiqa) – "Nimani o'rgandim? Nimani boshqacha qilardim?"[^69].

Semestr davomida 8 ta kkeys-stadi mashg'uloti o'tkaziladi (har 2 haftada 1 ta). Kkeylar murakkablashuv tamoyiliga amal qiladi: birinchi kkeylarda aniq, bir o'lchamli muammo (bitta to'g'ri javob bor), keyingilarida murakkab, ko'p o'lchamli muammolar (bir nechta muqobil yechim mavjud).

**3. Peer-Teaching (Tengdoshlarni o'qitish).** Bu usulda talabalar navbatma-navbat "o'qituvchi" va "o'quvchi" rollarini bajaradilar. "O'qituvchi" rolida talaba material tayyorlaydi, tushuntiradi, savollarga javob beradi va baholaydi. "O'quvchi" rolida esa u darsni kuzatadi, faol ishtirok etadi va teskari aloqa beradi[^70].

Peer-teaching mikroo'qitishdan farqi shundaki, bu erda "o'quvchilar" haqiqatan ham yangi materialni o'rganishadi – ya'ni ular nafaqat rol o'ynashadi, balki real o'qish jarayoni sodir bo'ladi. Bu real o'qitish tajribasiga yanada yaqinroq muhit yaratadi va o'qituvchining mas'uliyat hissini shakllantiradi.

*Peer-teaching formatining turlari:*
– *juftlikda o'qitish (pair teaching):* 2 talaba navbatma-navbat bir-birini o'qitadi;
– *kichik guruh o'qitishi (small group teaching):* 1 talaba 4-5 kishiga dars beradi;
– *ekspert guruhlari (jigsaw):* har bir talaba mavzuning bir qismini chuqur o'rganib, boshqalarga o'rgatadi;
– *o'qituvchi-assistent formati:* talaba o'qituvchiga yordamchi sifatida real darsda ishtirok etadi[^71].

Semestr davomida har bir talaba kamida 4 ta peer-teaching mashg'ulotida ishtirok etadi (2 ta "o'qituvchi" sifatida, 2 ta "o'quvchi" sifatida).



**4. Pedagogik simulyatsiya (Teaching Simulation).** Simulyatsiya usulida talabalar real dars muhitiga yaqin virtual yoki yarim-real sharoitda pedagogik faoliyat olib boradilar. Simulyatsiya turli pedagogik vaziyatlarni modellashtiradi va talabadan real vaqtda metodik qarorlar qabul qilishni talab etadi[^72].

*Simulyatsiya turlari:*
– *Rolli o'yin simulyatsiyasi* – talabalar "o'qituvchi" va turli xarakterdagi "o'quvchilar" rollarini bajarishadi. "O'quvchi" rollari oldindan belgilangan: "faol o'quvchi", "passiv o'quvchi", "haddan tashqari faol", "tushunmaydigan", "buzg'unchi" va h.k.;
– *Virtual simulyatsiya* – kompyuter dasturi (virtual metodik laboratoriya) orqali dars vaziyatlarini modellashtirish; talaba ekranda pedagogik qarorlar qabul qiladi va ularning oqibatlarini ko'radi;
– *Ssenariy asosidagi simulyatsiya* – oldindan tayyorlangan ssenariy bo'yicha dars o'tkazish, bunda kutilmagan vaziyatlar ssenariyga kiritilgan (masalan: "darsning 20-daqiqasida internet o'chadi")[^73].

*"Teskari sinf" (Flipped Classroom) formati.* Bu formatda nazariy material uy sharoitida mustaqil o'zlashtiriladi (video-ma'ruza, elektron o'quv materiali orqali), auditoriyada esa vaqt amaliy faoliyatga – muhokama, amaliy topshiriqlar, loyihalar, kkeys-tahlil, mikroo'qitishga sarflanadi[^74].

"Teskari sinf" formatida mashg'ulot tuzilmasi:
– *Uyda (video-ma'ruza orqali):* yangi nazariy materialni mustaqil o'zlashtirish (15-25 daqiqalik video-ma'ruza + o'z-o'zini tekshirish testi);
– *Auditoriyada:* qisqacha quiz – nazariy materialni o'zlashtirishni tekshirish (5 daqiqa) → savollar va muhokama (10 daqiqa) → asosiy amaliy faoliyat (50-55 daqiqa) → refleksiya va yakunlash (10 daqiqa).

Bu format auditoriya vaqtini nazariy materialga emas, balki amaliy ko'nikmalar shakllantirish uchun sarflash imkonini beradi. Semestr davomida mashg'ulotlarning 40-50% "teskari sinf" formatida o'tkaziladi[^75].

*II bosqichning kutilayotgan natijalari:*
– talaba informatika darslarini mustaqil loyihalay oladi (shablonsiz);
– turli pedagogik texnologiyalarni maqsadga muvofiq tanlay oladi va qo'llay oladi;
– pedagogik vaziyatlarni tahlil qilib metodik yechimlar taklif eta oladi;
– interaktiv elektron ta'lim resurslarini yarata oladi;
– mikroo'qitish tajribasiga ega va tengdoshlar teskari aloqasini konstruktiv qabul qila oladi;
– o'z darslarini mezonlar asosida tahlil qilish ko'nikmasiga ega.

*II bosqichni baholash vositalari:*
– mikroo'qitish baholash varaqasi (o'qituvchi + tengdoshlar bahosi);
– kkeys-stadi yozma tahlili (argumentatsiya sifati);
– mustaqil dars loyihasi (to'liq dars ishlanmasi – shablonsiz);
– interaktiv ETR yaratish loyihasi (H5P yoki boshqa vosita);
– portfolio (II bosqich materiallari);
– refleksiv kundalik (har bir mashg'ulotdan keyin)[^76].



**III BOSQICH: IJODIY-KREATIV (5-6 semestrlar) – BATAFSIL METODIKA**

III bosqichning didaktik maqsadi – talabalarning ijodiy metodik faoliyat tajribasini hosil qilish, innovatsion metodik yechimlar yaratish, murakkab elektron ta'lim resurslarini mustaqil ishlab chiqish va ilmiy-metodik izlanish olib borish qobiliyatini rivojlantirish. Bu bosqichda talaba "metodik muallif" darajasiga ko'tariladi – u nafaqat mavjud usullarni qo'llaydi, balki yangi metodik yechimlar yaratadi[^77].

Galperinning nazariyasiga ko'ra, bu bosqich "aqliy harakatlar" bosqichiga mos keladi – metodik faoliyat to'liq ichkilashgan (interiorizatsiya bo'lgan), talaba murakkab metodik vazifalarni tez, samarali va ijodiy hal eta oladi. Vigotskiy nazariyasiga ko'ra, talaba "yaqin rivojlanish zonasi"dan chiqib, mustaqil faoliyat zonasiga o'tgan[^78].

*Bosqichda qo'llaniladigan asosiy usullar va ularning batafsil metodikasi:*

**1. Metodik loyiha (Project-Based Learning).** Loyihaviy ta'lim III bosqichning markaziy usuli hisoblanadi. Har bir talaba semestr davomida kamida bitta katta metodik loyihani amalga oshiradi[^79].

*Loyiha turlari (talaba o'zi tanlaydi):*
– *Elektron ta'lim kursi loyihasi* – Moodle yoki boshqa LMS platformasida to'liq onlayn kurs yaratish (kamida 8 ta dars/modul);
– *Video-darslar seriyasi loyihasi* – bir informatika mavzusi bo'yicha 5-8 ta professional video-dars yaratish (rejalashtirish, yozuv, montaj, platforma yuklash);
– *Interaktiv o'quv qo'llanma loyihasi* – H5P, Articulate yoki boshqa vositalar yordamida interaktiv elektron qo'llanma yaratish;
– *Gamifikatsiya loyihasi* – o'yin elementlari (ballar, darajalar, mukofotlar, reyting) asosida o'quv moduli yaratish;
– *Pedagogik tadqiqot loyihasi* – aniq metodik muammoni tadqiq etish va natijalarni ilmiy maqola shaklida rasmiylastirlsh[^80].

*Loyiha ishlash algoritmi:*
1) Muammo aniqlash va mavzuni tanlash (1-hafta) – talaba real pedagogik muammoni aniqlaydi va loyiha mavzusini tanlaydi;
2) Adabiyotlar tahlili va rejalashtirish (2-3-hafta) – mavjud tajribani o'rganish, loyiha rejasini tuzish;
3) Loyihani amalga oshirish (4-12-hafta) – asosiy ishlar davri; oraliq konsultatsiyalar (har 2 haftada);
4) Sinov va takomillashtirish (13-14-hafta) – loyihani sinab ko'rish (usability testing), kamchiliklarni tuzatish;
5) Taqdimot va himoya (15-16-hafta) – loyihani guruh oldida taqdim etish va savolllarga javob berish[^81].

*Loyihani baholash mezonlari (rubrika):*
– muammoning dolzarbligi va aniq formulirovkasi (0-10);
– nazariy asoslanganlik (0-10);
– texnik ijro sifati (0-10);
– pedagogik maqsadga muvofiqligi (0-10);
– foydalanish qulayligi – UX (0-10);
– originallik va innovatsion element (0-10);
– taqdimot sifati (0-10);
– refleksiya va o'z-o'zini baholash (0-10)[^82].

**2. Design Thinking metodi.** Design thinking – bu murakkab muammolarga ijodiy yechimlar topishning tuzilmaviy yondashuvi bo'lib, u besh bosqichdan iborat tsiklik jarayon: empatiya (empathize), muammoni aniqlash (define), g'oya generatsiya qilish (ideate), prototip yaratish (prototype), sinash (test)[^83].

*Metodik tayyorgarlik kontekstida design thinking qo'llanilishi:*

– *Empatiya bosqichi:* o'quvchilarning qiyinchiliklarini, ehtiyojlarini chuqur o'rganish – kuzatish, suhbat, anketa. Masalan: "9-sinf o'quvchilari dasturlashda nimaga eng ko'p qiynaladi? Nima ularni motivatsiya qiladi?";
– *Muammo aniqlash bosqichi:* "Qanday qilib [aniq muammo]ni hal qilish mumkin?" shaklida muammoni aniq formulirovka qilish. Masalan: "Qanday qilib 9-sinf o'quvchilarining Python dasturlash tilini o'rganish motivatsiyasini oshirish mumkin?";
– *G'oya generatsiya bosqichi:* aqliy hujum (brainstorming) orqali iloji boricha ko'p metodik yechimlar generatsiya qilish (sifat emas, miqdor muhim; tanqid yo'q);
– *Prototip bosqichi:* eng istiqbolli 1-2 ta g'oyani aniq metodik yechim (dars ishlanmasi, elektron resurs, o'quv o'yini) shaklida "prototip"lash;
– *Sinash bosqichi:* prototipni real yoki simulyatsiya sharoitida sinab ko'rish, natijalarni tahlil qilish va takomillashtirish[^84].

Design thinking talabalarning kreativ tafakkurini rivojlantirishga, noan'anaviy yechimlar topishga, foydalanuvchiga (o'quvchiga) yo'naltirilgan fikrlashga o'rgatadi. Semestr davomida 2-3 ta design thinking sprint (har biri 2-3 mashg'ulot) o'tkaziladi.



**3. Refleksiv portfolio va ilmiy-amaliy faoliyat.** Portfolio III bosqichda yakuniy shaklini oladi va talabaning butun ta'lim davomidagi metodik o'sishini aks ettiradi[^85].

*Yakuniy portfolio tarkibi:*
– kasbiy rivojlanish rejasi va uning bajarilishi tahlili;
– eng yaxshi dars ishlanmalar to'plami (kamida 10 ta, turli mavzular va usullar);
– mikroo'qitish va real dars video-yozuvlari (kamida 3 ta);
– yaratilgan elektron ta'lim resurslari namunalari;
– refleksiv yozuvlar (har bir muhim mashg'ulot va amaliyotdan keyin);
– tengdoshlar va mentorlardan olingan teskari aloqa materiallari;
– metodik loyiha materiallari;
– ilmiy maqola yoki konferensiya ma'ruzasi matni;
– o'z-o'zini baholash va rivojlanish yakuniy tahlili[^86].

*Ilmiy-amaliy konferensiya.* Har semestr oxirida talabalar uchun mini-konferensiya tashkil etiladi. Talabalar o'z loyihalari, innovatsion metodik yechimlari yoki tadqiqot natijalarini taqdim etadilar. Konferensiya akademik muloqot ko'nikmalarini, ilmiy taqdimot malakalarini va argumentatsiya qobiliyatini rivojlantiradi. Eng yaxshi ishlar haqiqiy ilmiy konferensiyalarga tavsiya etiladi[^87].

*III bosqichning kutilayotgan natijalari:*
– talaba innovatsion metodik yechimlar yarata oladi;
– murakkab elektron ta'lim resurslarini mustaqil ishlab chiqa oladi;
– ilmiy-metodik izlanish olib bora oladi va natijalarni rasmiylashtira oladi;
– o'z metodik faoliyatini chuqur va ob'ektiv tahlil qila oladi, takomillashtira oladi;
– metodik portfolio yakunlangan va taqdim etilgan;
– ilmiy maqola yoki konferensiya ma'ruzasi tayyorlangan;
– kasbiy rivojlanish rejasi tuzilgan va amalga oshirish boshlangan.

*III bosqichni baholash vositalari:*
– metodik loyiha (ekspert baholash, rubrika bo'yicha 0-80 ball);
– yakuniy portfolio (kompleks baholash);
– ilmiy-amaliy konferensiya ma'ruzasi (baholash varaqasi);
– pedagogik amaliyot natijalaari (mentor va kuzatuvchilar bahosi);
– yakuniy integrativ diagnostik test;
– integrativ ekspert baholash (metodik tayyorgarlikning barcha 4 komponenti)[^88].

**Texnologiyaning differensial (individual) elementlari.** Ishlab chiqilgan texnologiyada individual ta'lim yo'nalishi (individual learning trajectory) imkoniyati nazarda tutilgan. Bu quyidagicha amalga oshiriladi[^89]:

*1. Diagnostika asosida individualizatsiya.* Har bir bosqich boshidagi diagnostika natijalariga ko'ra talabalar uchta shartli guruhga ajratiladi: a) kuchli guruh – tezlashtirilgan dastur, murakkablashtirilgan vazifalar; b) o'rtacha guruh – standart dastur; v) qo'llab-quvvatlash guruhi – qo'shimcha tushuntirishlar, soddalashtirilgan vazifalar, ko'proq scaffolding. Biroq guruhlar qat'iy emas – talaba istalgan vaqtda bir guruhdan boshqasiga o'tishi mumkin.

*2. Tanlash erkinligi.* Talabalar bir qator vazifalarni o'zlari tanlashi mumkin: loyiha mavzusi va turi, kkeys tahlili uchun vaziyat, elektron resurs turi, portfolio shakli. Bu E.Deci va R.Rayanning o'z-o'zini aniqlash nazariyasi (Self-Determination Theory) bo'yicha muxtoriyat (autonomy) ehtiyojini qondiradi va ichki motivatsiyani oshiradi.

*3. Sur'at individualizatsiyasi.* LMS platformasi imkoniyatlari tufayli talabalar nazariy materiallarni o'z sur'atlarida o'zlashtirishi mumkin – video-ma'ruzalarni qayta-qayta ko'rish, interaktiv topshiriqlarni takroran bajarish, qo'shimcha materiallardan foydalanish. Asosiy shart – bosqich oxiridagi diagnostikadan muvaffaqiyatli o'tish.

*4. Qo'shimcha resurslar.* Zaif talabalar uchun qo'shimcha o'quv materiallar, video-tushuntirishlar va mashq topshiriqlari tayyorlangan. Kuchli talabalar uchun esa murakkablashtirilgan loyihalar, ilmiy maqolalar va qo'shimcha tadqiqot vazifalari taklif etiladi[^90].

**Texnologiyaning samaradorligi shartlari.** Ishlab chiqilgan texnologiyaning samarali amalga oshirilishi uchun quyidagi shartlar zarur:

*Tashkiliy shartlar:* o'quv rejada metodik fanlarga yetarli vaqt (kamida 20-24 kredit); guruh hajmining optimalligi (15-20 talaba); pedagogik amaliyot muddatining uzunligi (kamida 12 hafta); fanlararo integratsiyaning ta'minlanishi.

*Moddiy-texnik shartlar:* zamonaviy kompyuter sinflari; barqaror internet aloqasi; zamonaviy dasturiy ta'minot; LMS platformasi (Moodle); video-yozuv uskunalari (mikroo'qitish uchun).

*Kadrlar sharti:* metodik fanlarni o'qituvchi pedagoglarning o'zlari zamonaviy texnologiyalardan foydalanish va innovatsion usullarni qo'llash malakalariga ega bo'lishi; mentorlik va koaching ko'nikmalarining mavjudligi.

*Metodik shartlar:* zamonaviy o'quv-metodik materiallar; elektron ta'lim resurslari bazasi; namunaviy dars ishlanmalar to'plami; kkeys-bank; video-kutubxona[^91].

**Xulosa.** Ushbu bo'limda bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirish texnologiyasi va bosqichma-bosqich metodikasi batafsil tavsiflanadi. Texnologiya uch bosqichdan iborat bo'lib, har bir bosqichda maxsus usullar qo'llaniladi: I bosqichda – muammoli ma'ruza, video-tahlil, scaffolding asosida dars loyihalash; II bosqichda – mikroo'qitish, kkeys-stadi, peer-teaching, simulyatsiya, "teskari sinf"; III bosqichda – metodik loyiha, design thinking, refleksiv portfolio, ilmiy-amaliy konferensiya. Texnologiya individual ta'lim yo'nalishi imkoniyatini nazarda tutadi va samarali amalga oshirilishi uchun zarur shartlar aniqlangan.

---



## 2.3. Бўлажак информатика ўқитувчиларининг методик тайёргарлигини ривожлантиришнинг электрон-методик таъминоти

Ishlab chiqilgan model va texnologiyani amaliyotda samarali tatbiq etish uchun maxsus elektron-metodik ta'minot tizimi yaratildi. Ushbu bo'limda elektron-metodik ta'minotning nazariy asoslari, tarkibiy qismlari, texnologik yechimlari va foydalanish metodikasi batafsil tavsiflanadi.

**Elektron-metodik ta'minot – zamonaviy ta'limning zaruriy komponenti.** Zamonaviy ta'lim tizimida elektron ta'lim resurslari va raqamli vositalarning roli yildan-yilga ortib bormoqda. Elektron-metodik ta'minot (EMT) – bu ta'lim jarayonini axborot-texnologik jihatdan qo'llab-quvvatlovchi, o'qituvchi va talabaning metodik faoliyatini samarali tashkil etishga xizmat qiluvchi raqamli resurslar, vositalar va platformalar majmuasidir[^92].

EMTning ta'limdagi rolini belgilovchi bir nechta muhim omillar mavjud. Birinchidan, zamonaviy talabalar "raqamli avlod" (digital natives) vakillaridirlar – ular raqamli muhitda o'sganlar va raqamli vositalar bilan ishlashga odatlangan[^93]. Ikkinchidan, informatika o'qituvchisini tayyorlashda EMT nafaqat o'qitish vositasi, balki o'rganish ob'ekti hamdir – bo'lajak o'qituvchi o'zi ETR yaratish va qo'llash ko'nikmalarini egallashi kerak. Uchinchidan, EMT individual ta'lim yo'nalishini (trajectory) ta'minlash, monitoring amalga oshirish va teskari aloqa berish imkoniyatlarini kengaytiradi.

**Elektron ta'lim resurslari yaratishning nazariy asoslari.** Elektron ta'lim resurslarini yaratishda bir nechta fundamental nazariy yondashuvlarga tayanamiz.

*R.Mayerning multimedia o'qitish nazariyasi (Multimedia Learning Theory).* R.Mayer ikki kanalli (dual-channel) qayta ishlash modeliga asoslanib, multimedia ta'lim materiallarini yaratishning ilmiy tamoyillarini ishlab chiqqan[^94]. Asosiy tamoyillar:

1) *Multimedia tamoyili* – faqat matndan iborat material emas, matn + vizual element (rasm, sxema, animatsiya) birgalikda taqdim etilishi o'zlashtirishni yaxshilaydi;
2) *Qo'shni joylashuv (contiguity) tamoyili* – bir-biriga tegishli matn va rasm bir-biriga yaqin joylashtirilishi kerak (alohida sahifalarda emas);
3) *Vaqtiy sinxronlik (temporal contiguity) tamoyili* – animatsiya va unga oid og'zaki sharh bir vaqtda berilishi kerak (ketma-ket emas);
4) *Kogerentlik (coherence) tamoyili* – o'quv maqsadiga bog'liq bo'lmagan ortiqcha materiallar (dekorativ rasm, fon musiqa) olib tashlanishi kerak;
5) *Modallik (modality) tamoyili* – animatsiya bilan birga og'zaki sharh (audio) yozma matndan samaraliroq;
6) *Ortiqchalik (redundancy) tamoyili* – animatsiya + audio sharh + yozma matn bir vaqtda – ortiqcha; ikkalasi yetarli;
7) *Segmentatsiya (segmenting) tamoyili* – uzun, uzluksiz taqdimot emas, qisqa segmentlarga ajratilgan material yaxshiroq o'zlashtiriladi;
8) *Signalizatsiya (signaling) tamoyili* – muhim elementlarni ajratib ko'rsatish (rang, o'q, ramka) diqqatni to'g'ri yo'naltiradi[^95].

Ushbu tamoyillar bizning elektron-metodik ta'minotning barcha vizual va multimedia komponentlarini yaratishda asosiy ilmiy yo'riqnoma sifatida qo'llandi.

*Konstruktivistik ta'lim dizayni (Constructivist Instructional Design).* Konstruktivizm nuqtai-nazaridan, samarali elektron ta'lim resurslari talabaning faol bilim qurishini ta'minlashi kerak[^96]. Bu quyidagi talablarni belgilaydi:
– material faqat "ma'lumot beruvchi" emas, balki "faoliyatga undovchi" bo'lishi kerak;
– interaktiv elementlar (savol, topshiriq, simulyatsiya) zarur;
– talaba o'z o'rganish jarayonini nazorat qilish imkoniyatiga ega bo'lishi kerak;
– real hayot va kasbiy faoliyat bilan bog'liqlik ta'minlanishi kerak.

*ADDIE modeli (Analysis, Design, Development, Implementation, Evaluation).* Elektron ta'lim resurslarini yaratishning sistematik yondashuvi sifatida ADDIE modeli qo'llanildi[^97]:
– *Analysis (tahlil)* – maqsadli auditoriya ehtiyojlari, mavjud bilim darajasi, texnik imkoniyatlar tahlili;
– *Design (loyihalash)* – o'quv maqsadlari, mazmun tuzilmasi, baholash usullarini belgilash;
– *Development (ishlab chiqish)* – materiallarni yaratish, dasturlash, testlash;
– *Implementation (joriy etish)* – materiallarni platformaga yuklash, foydalanuvchilarga kirish berish;
– *Evaluation (baholash)* – samaradorlikni tekshirish, foydalanuvchi fikrlarini to'plash, takomillashtirish.



**Elektron-metodik ta'minot tizimining tarkibiy qismlari.** Ishlab chiqilgan EMT tizimi uchta asosiy komponentdan iborat: I) Elektron o'quv-metodik majmua (EOMM); II) Virtual metodik laboratoriya (VML); III) Baholash va monitoring tizimi (BMT). Quyida har bir komponentni batafsil tavsiflaymiz.

**I. ELEKTRON O'QUV-METODIK MAJMUA (EOMM)**

EOMM – bu metodik tayyorgarlikni rivojlantirish uchun zarur bo'lgan barcha o'quv materiallarini yaxlit tizim shaklida taqdim etuvchi elektron resurslar to'plami. U Moodle LMS platformasi asosida yaratilgan va quyidagi tarkibiy qismlardan iborat[^98]:

**A. Interaktiv ma'ruzalar majmuasi (36 ta ma'ruza).** Har bir ma'ruza R.Mayerning multimedia tamoyillariga muvofiq quyidagi elementlardan iborat:
– asosiy matn materiali (nazariy ma'lumot, misollar, tushuntirishlar);
– multimediyali taqdimot (15-25 slayd, vizual elementlar bilan boyitilgan);
– video-sharh (10-20 daqiqalik qisqa ma'ruza – o'qituvchining og'zaki tushuntirishi);
– infografika va tuzilmaviy sxemalar (murakkab tushunchalarni vizuallashtirish);
– o'z-o'zini tekshirish savollari (har bir ma'ruza oxirida 5-8 ta tezkor savol – formativ baholash);
– qo'shimcha o'qish uchun manbalar ro'yxati (darslik sahifalari, maqolalar, veb-resurslar)[^99].

Ma'ruzalar 6 ta modulga taqsimlangan (har bir modulda 6 ta ma'ruza):
– 1-modul: Informatika o'qitish metodikasi asoslari;
– 2-modul: Zamonaviy pedagogik texnologiyalar;
– 3-modul: Dars loyihalash texnologiyasi;
– 4-modul: Elektron ta'lim resurslari;
– 5-modul: Baholash metodikasi;
– 6-modul: Kasbiy rivojlanish va refleksiya.

Ma'ruzalar ketma-ket ochiladi (sequential release) – talaba oldingi ma'ruzadagi o'z-o'zini tekshirish testidan kamida 60% to'plash kerak, shundagina keyingi ma'ruza ochiladi. Bu talabaning materialni haqiqatan o'zlashtirishini ta'minlaydi[^100].

**B. Elektron o'quv qo'llanma "Informatika o'qitish metodikasi".** Qo'llanma interaktiv formatda tayyorlangan bo'lib, quyidagi xususiyatlarga ega:
– hajmi: 12 bob, taxminan 380 sahifa;
– multimedia kontenti: 180+ rasm, sxema va jadval; 50+ video-fragment (namoyish, misol); 35 ta animatsiya (jarayon va algoritmlar);
– interaktiv elementlar: 120+ pop-up izohlar (atamalar tushuntirishi); 45 ta kengaytiriladigan qism ("batafsil o'qish"); giper-havolalar tizimi (bob ichida va boblar o'rtasida);
– navigatsiya: ichki qidiruv funksiyasi; bo'limlar daraxti (sidebar); "biz qayerdamiz" ko'rsatkichi;
– o'z-o'zini tekshirish: har bir bob oxirida 10-15 ta savol va mashq;
– format: HTML5 (barcha zamonaviy brauzerlar va mobil qurilmalarda ochiladi)[^101].

*Qo'llanmaning har bir bobi quyidagi standart tuzilmaga ega:*
1) bob maqsadlari – "O'qib bo'lgandan keyin siz ... bilasiz / ... qila olasiz";
2) kalit so'zlar va tushunchalar ro'yxati;
3) asosiy matn (nazariy material + amaliy misollar + illustratsiyalar);
4) "Amaliyotda" rubrukasi – real dars misollaridan parchalar, video-fragmentlar;
5) "Fikr yuriting" rubrukasi – muammoli savollar, muhokama uchun vaziyatlar;
6) bob xulosasi (qisqacha asosiy g'oyalar);
7) o'z-o'zini tekshirish savollari va mashqlari;
8) amaliy topshiriqlar (3 daraja: oddiy, o'rtacha, murakkab);
9) qo'shimcha manbalar (darsliklar, maqolalar, veb-saytlar)[^102].

**C. Amaliy topshiriqlar banki (180+ topshiriq).** Topshiriqlar banki metodik tayyorgarlikning barcha to'rt komponentini rivojlantirishga qaratilgan bo'lib, uch darajaga ajratilgan:
– *1-daraja (reproduktiv):* tayyor namunalar bo'yicha ishlash, to'ldirish, moslashtirish – 60 ta topshiriq;
– *2-daraja (produktiv):* mustaqil yechim topish, loyihalash, tahlil qilish – 70 ta topshiriq;
– *3-daraja (kreativ):* ijodiy yechimlar yaratish, innovatsion loyihalar – 50 ta topshiriq[^103].

*Topshiriq turlari:*
– dars rejasi tuzish (turli mavzular, turli sinf darajalari, turli usullar);
– pedagogik vaziyat tahlili (kkeys formatida, muhokama savollari bilan);
– elektron ta'lim resursi yaratish (taqdimot, interaktiv test, video-fragment);
– baholash mezonlarini (rubrika) ishlab chiqish;
– dars tahlili yozish (video-darsga yozma tahlil);
– metodik tavsiya tayyorlash (muayyan muammo bo'yicha);
– innovatsion dars loyihalash (yangi texnologiya qo'llash).

**D. Video-materiallar kutubxonasi (85+ video).** Kutubxona to'rt bo'limdan iborat:
– *namunaviy darslar* (25 ta to'liq dars video-yozuvi) – turli mavzular, turli sinf, turli usullar;
– *metodist-ekspertlar sharhlari* (15 video) – tajribali o'qituvchilar va metodistlarning maslahat va tavsiyalari;
– *talabalar mikroo'qitish namunalari* (20 video) – turli daraja namunalari (yaxshi va takomillashtirish talab etadigan);
– *texnologik yo'riqnomalar (tutorials)* (25 video) – Moodle, H5P, video-montaj, taqdimot yaratish va boshqa dasturiy vositalar bilan ishlash darsliklari[^104].

**E. Glossariy – metodik terminlar lug'ati (250+ atama).** Glossariy o'zbek, rus va ingliz tillarida tuzilgan. Har bir atama uchun quyidagi ma'lumot berilgan: atamaning ta'rifi, foydalanish misollari, bog'liq (yaqin) atamalar, manba. Glossariy alfavit tartibida va tematik (mavzu bo'yicha) tartiblangan. Qo'llanma va ma'ruzalardagi atamalar to'g'ridan-to'g'ri glossariyga giperhavolalar orqali bog'langan[^105].



**II. VIRTUAL METODIK LABORATORIYA (VML)**

Virtual metodik laboratoriya – bu talabalarning metodik ko'nikmalarini xavfsiz virtual muhitda rivojlantirish uchun mo'ljallangan interaktiv platforma. VMLda talabalar real sinf sharoitiga yaqin muhitda dars loyihalash, pedagogik qarorlar qabul qilish va elektron resurslar yaratish tajribasini orttiradilar – bunda hech qanday xato "haqiqiy" salbiy oqibat keltirmaydi[^106].

VML HTML5, JavaScript (React.js frontend) va PHP (Laravel backend) texnologiyalari asosida ishlab chiqilgan bo'lib, brauzer orqali ishlaydi (qo'shimcha dastur o'rnatish shart emas).

*VML tarkibiy modullari:*

**A. Dars loyihalash simulyatori (Lesson Design Simulator).** Bu modul talabaga virtual muhitda informatika darsini bosqichma-bosqich loyihalash imkonini beradi va har bir qadamda real vaqtda teskari aloqa (feedback) beradi[^107].

*Simulyator funksiyalari:*
1) *Mavzu va sinf tanlash* – talaba informatika o'quv dasturidagi istalgan mavzuni va sinf darajasini (5-11 sinf) tanlaydi;
2) *Maqsadlarni aniqlash* – talaba dars maqsadlarini yozadi; tizim Blum taksonomiyasi asosida maqsadlar formulirovkasini avtomatik tekshiradi va tavsiyalar beradi (masalan: "Maqsad juda umumiy. Aniqroq, o'lchanadigan shaklda ifodalang");
3) *Dars bosqichlarini rejalashtirish* – talaba dars bosqichlarini (kirish, yangi mavzu, mustahkamlash, baholash) belgilaydi va har biriga vaqt ajratadi; tizim optimal vaqt taqsimotini tavsiya qiladi;
4) *Usullarni tanlash* – talaba har bir bosqich uchun o'qitish usulini tanlaydi; tizim tanlangan usullarning maqsadga mosligini baholaydi va ogohlantirish beradi;
5) *Materiallar tanlash* – talaba o'quv materiallar, topshiriqlar, vositalarni ko'rsatadi;
6) *Yakuniy tahlil* – tizim dars rejasining umumiy sifatini baholaydi (mezonlar bo'yicha balllar) va takomillashtirish tavsiyalari beradi;
7) *Eksport* – tayyor dars rejasi Word yoki PDF formatida yuklab olinadi[^108].

*Simulyatorning o'ziga xos afzalligi* – u har bir qadamda tezkor, konstruktiv teskari aloqa beradi. Masalan, agar talaba 45 daqiqalik darsning 30 daqiqasini ma'ruzaga ajratsa, tizim ogohlanadi: "Diqqat! Ma'ruza vaqti dars vaqtining 67% ini tashkil etmoqda. Zamonaviy standartlarga ko'ra, o'quvchilarning faol ishtirok etishi uchun amaliy qismga ko'proq vaqt ajrating. Tavsiya: ma'ruza – 30-40%, amaliy ish – 50-60%, baholash – 10%."

Bu tezkor teskari aloqa talabaga xatolarni darhol ko'rishiga va tuzatishiga imkon beradi – real darsda bunday imkoniyat yo'q (xatoning oqibati faqat darsdan keyin bilinadi)[^109].

**B. Pedagogik vaziyatlar simulyatori (Teaching Scenarios Simulator).** Bu modul turli pedagogik vaziyatlarni modellashtiradi va talabadan real vaqtda metodik qarorlar qabul qilishni talab etadi. Bu "pedagogik kompyuter o'yini" ga o'xshash – talaba qarorlar qabul qiladi va ularning oqibatlarini ko'radi[^110].

*Simulyator tuzilmasi:*
– *Vaziyat tavsifi* – matn, rasm yoki qisqa video orqali pedagogik vaziyat taqdim etiladi;
– *Qaror qabul qilish* – talabaga 3-5 ta muqobil variant taklif etiladi (ba'zi vaziyatlarda erkin javob yozish imkoniyati ham mavjud);
– *Natija* – tanlangan variantning oqibatlari ko'rsatiladi va vaziyat yangi holat bilan davom etadi (tarmoqlanuvchi ssenariy);
– *Yakuniy tahlil* – vaziyat tugagandan keyin tizim talabaning qarorlarini tahlil qiladi, kuchli va zaif tomonlarni ko'rsatadi;
– *Refleksiya* – talaba o'z qarorlarini yozma tahlil qiladi ("Nima uchun shu variantni tanladim? Boshqacha qilardimmi?")[^111].

*Simulyatorda 64 ta vaziyat mavjud, ular quyidagi kategoriyalarga ajratilgan:*
– sinf boshqaruvi vaziyatlari (16 ta) – masalan: "Dars boshlanganiga 5 daqiqa bo'ldi, 8 o'quvchi hali kelmagan. Nima qilasiz?";
– texnik nosozlik vaziyatlari (12 ta) – masalan: "Dasturlash darsida server ishlamay qoldi. 25 o'quvchi kutib turibdi";
– o'quvchilar motivatsiyasi bilan bog'liq vaziyatlar (12 ta) – masalan: "11-sinf o'quvchilari 'informatika bizga kerak emas' deyishmoqda";
– differensial ta'lim vaziyatlari (10 ta) – masalan: "Sinfda 3 o'quvchi Python yaxshi biladi, 22 tasi esa yangi boshlaydi";
– baholash bilan bog'liq vaziyatlar (8 ta) – masalan: "O'quvchi loyihani internet saytidan ko'chirib keltirganiga shubha bor";
– ota-onalar bilan muloqot vaziyatlari (6 ta)[^112].

Har bir vaziyat murakkablik darajasi bo'yicha belgilangan (1-3 daraja). Talaba bosqichma-bosqich murakkab vaziyatlarga o'tadi. Birinchi daraja vaziyatlarida muammo aniq va yechim nisbatan oddiy, uchinchi daraja vaziyatlarida esa muammo murakkab, ko'p qirrali va bir nechta yechim mumkin.

**C. Interaktiv dars tahlili moduli (Lesson Analysis Tool).** Bu modul talabaga video-darslarni ko'rish va ularni tizimli mezonlar asosida baholash imkonini beradi[^113].

*Modul funksiyalari:*
– video-darsni ko'rish (25 ta namunaviy dars kutubxonadan);
– vaqt belgilari (timestamps) yordamida darsning turli qismlariga tez o'tish;
– har bir dars bosqichini mezonlar bo'yicha baholash (5 balli shkala);
– matnli sharhlar yozish (har bir bosqichga alohida);
– yakuniy tahlil hisobotini avtomatik shakllantirish;
– boshqa talabalar tahlillari bilan solishtirish (anonymous peer comparison);
– o'qituvchi sharhi va tavsiyalari bilan tanishish (dars tahlili topshirilgandan keyin).

**D. ETR konstruktori (E-Resource Builder).** Bu modul talabaga sodda elektron ta'lim resurslarini yaratish imkonini beradi – dasturlash bilimisiz ham. Konstruktor "drag-and-drop" (tortib tashlash) interfeysi asosida ishlaydi[^114].

*Yaratish mumkin bo'lgan resurslar:*
– interaktiv taqdimotlar (slaydlar + animatsiya effektlari);
– flashcardlar (bilim kartochkalari – savol bir tomonda, javob ikkinchi tomonda);
– interaktiv testlar (bir nechta to'g'ri javob, ochiq javob, mos qo'yish turlari);
– timeline (xronologik chiziqlar – masalan, informatika tarixi);
– interaktiv rasmlar (hotspots – rasm ustida bosilganda ma'lumot ko'rinadi);
– sodda o'yin elementlari (crossword, word search, matching pairs, millionaire).

Konstruktor talabalar uchun "boshlang'ich nuqta" vazifasini bajaradi – u yaratish jarayonining asosiy prinsiplarini o'rgatadi. Keyinchalik talabalar murakkab professional vositalar (H5P, Articulate Storyline, Adobe Captivate) bilan ishlashga o'tadilar[^115].



**III. BAHOLASH VA MONITORING TIZIMI (BMT)**

Baholash va monitoring tizimi talabalarning metodik tayyorgarlik darajasini diagnostika qilish, rivojlanish dinamikasini kuzatish va teskari aloqa ta'minlash uchun mo'ljallangan. BMT modelning natija-baholovchi blokini texnik jihatdan qo'llab-quvvatlaydi[^116].

*BMT tarkibiy qismlari:*

**A. Diagnostik testlar tizimi.** Har bir bosqich uchun kirish (pre-test) va chiqish (post-test) diagnostik testlari ishlab chiqilgan. Testlar metodik tayyorgarlikning to'rt komponenti bo'yicha tuzilgan va adaptiv xarakterga ega – ya'ni talabaning javoblariga qarab savollar murakkabligi avtomatik moslashadi[^117].

| Test turi | Savollar soni | Vaqt | Maqsad |
|-----------|--------------|------|--------|
| Boshlang'ich diagnostika | 40 | 45 daq | Umumiy daraja aniqlash |
| I bosqich kirish testi | 30 | 30 daq | Nazariy bilim darajasi |
| I bosqich chiqish testi | 30 | 30 daq | O'zlashtirishni baholash |
| II bosqich kirish testi | 35 | 35 daq | Ko'nikmalar bazasi |
| II bosqich chiqish testi | 35 | 35 daq | Produktiv ko'nikmalar |
| III bosqich kirish testi | 40 | 40 daq | Kompetensiya darajasi |
| III bosqich chiqish testi | 40 | 40 daq | Ijodiy kompetensiyalar |
| Yakuniy integrativ test | 60 | 60 daq | Umumiy yakuniy daraja |

**B. Elektron portfolio tizimi (e-Portfolio).** Portfolio tizimi talabaning butun ta'lim davomidagi metodik faoliyat mahsulotlarini tizimli saqlash, tashkil etish va taqdim etish uchun xizmat qiladi[^118].

*Portfolio tuzilmasi:*
– shaxsiy profil va kasbiy rivojlanish rejasi;
– I bosqich materiallari (dars rejalari, tahlillar, testlar natijalari);
– II bosqich materiallari (mikroo'qitish videolari, kkeys tahlillari, ETR namunalari);
– III bosqich materiallari (loyihalar, tadqiqot natijalari, innovatsion ishlanmalar);
– refleksiv kundalik (har bir muhim mashg'ulotdan keyin yozma refleksiya);
– sertifikatlar, yutuqlar, qo'shimcha kurslar;
– teskari aloqa materiallari (o'qituvchi va tengdoshlardan olingan sharhlar).

*Texnik xususiyatlar:* bulutli saqlash (5 GB har bir talaba); turli formatlar (doc, pdf, ppt, mp4, jpg); sharing funksiyasi; sharhlar tizimi; statistika; PDF/veb eksport[^119].

**C. Peer Assessment (tengdoshlar tomonidan baholash) moduli.** Bu modul talabalarning bir-birlarining ishlarini (dars rejalari, ETR, loyihalar) oldindan belgilangan rubrika asosida baholash va konstruktiv teskari aloqa berish imkonini yaratadi[^120].

*Peer Assessment jarayoni:*
1) talaba o'z ishini tizimga yuklaydi;
2) tizim avtomatik ravishda 2-3 ta "baholovchi" tayinlaydi (random + anonymous);
3) baholovchilar ishni rubrika (mezonlar jadvali) asosida baholaydi (har bir mezon 1-5 ball);
4) baholovchilar yozma sharh va takomillashtirish tavsiyalari yozadi;
5) talaba o'z ishiga berilgan baholar va sharhlarni ko'radi;
6) talaba baholovchilar sharhlariga javob yozishi mumkin (dialog);
7) o'qituvchi jarayonni kuzatadi va zarur bo'lsa korrektsiya kiritadi.

*Peer assessment pedagogik afzalliklari:*
– talaba boshqalarning ishlarini tahlil qilish orqali o'z tanqidiy tafakkurini rivojlantiradi;
– keng va xilma-xil teskari aloqa oladi (bir nechta nuqtai-nazar);
– baholash mezonlari bilan ishlash orqali "yaxshi ish nima?" savoliga aniq tushuncha shakllanadi;
– mas'uliyat hissi rivojlanadi (men ham sifatli baho berishim kerak);
– o'qituvchining ish yukini kamaytiradi (hamma ishni o'zi baholamaydi)[^121].

**D. Progress Monitoring (rivojlanish monitoring) moduli.** Bu modul talabaning metodik tayyorgarlik darajasining vaqt o'tishi bilan o'zgarishini vizual, tushunarli shaklda ko'rsatadi[^122].

*Talaba uchun dashboard:*
– umumiy rivojlanish grafigi (vaqt bo'yicha ball o'zgarishi – chiziqli grafik);
– komponentlar bo'yicha rivojlanish (4 ta alohida radar/spider grafik);
– topshiriqlar bajarilishi statistikasi (bajarilgan/bajarilmagan, o'rtacha ball);
– test natijalari dinamikasi (har bir test natijasi);
– portfolio faolligi (yuklangan materiallar soni, refleksiya yoziganlik);
– kuchli va zaif tomonlar tahlili (avtomatik aniqlash);
– individual tavsiyalar (tizim tomonidan generatsiya: "Sizning refleksiv ko'nikmalaringiz past – refleksiv kundalikni muntazam to'ldiring").

*O'qituvchi uchun dashboard:*
– guruh bo'yicha umumiy statistika (o'rtacha ball, taqsimot);
– har bir talabaning individual natijalari (bir qarashda);
– "xavf guruhi" (at-risk students) – past natijalar ko'rsatayotgan talabalar avtomatik belgilanadi;
– komponentlar bo'yicha qiyosiy tahlil (qaysi komponentda guruh yaxshi, qaysi erda muammo);
– faollik statistikasi (kim materiallardan qancha foydalanyapti, kim faol emas);
– early warning system – erta ogohlantirish (agar talaba 2 hafta platformaga kirmasa – signal)[^123].



**Texnologik yechimlar va arxitektura.** Elektron-metodik ta'minot tizimining texnik arxitekturasi zamonaviy veb-texnologiyalarga asoslanadi[^124]:

*Server tomoni (Backend):*
– Moodle LMS 4.x – asosiy ta'limni boshqarish platformasi (kurslar, topshiriqlar, testlar, forum);
– PHP 8.x (Laravel framework) – maxsus modullar (simulyatorlar, portfolio, monitoring);
– MySQL 8.x / MariaDB – ma'lumotlar bazasi;
– Redis – kesh tizimi (tez ishlash uchun);
– Nginx – veb-server (yuqori tezlik, xavfsizlik).

*Mijoz tomoni (Frontend):*
– HTML5, CSS3, JavaScript – asosiy veb-texnologiyalar;
– React.js – interaktiv komponentlar (simulyatorlar, dashboard);
– Bootstrap 5 – responsiv dizayn (har qanday ekran o'lchami uchun moslashadi);
– Chart.js – grafiklar, diagrammalar (monitoring uchun);
– H5P – interaktiv ta'lim kontentlari (testlar, kartalar, timeline).

*Infratuzilma:*
– OTM serverlari yoki bulutli hosting;
– SSL/TLS sertifikati (ma'lumotlar xavfsizligi);
– CDN (Content Delivery Network) – media fayllarni tez yuklanishi;
– Avtomatik zaxira nusxalash (backup) – kunlik[^125].

*Minimal texnik talablar:*
– Talaba uchun: internet aloqasi (kamida 2 Mbit/s), zamonaviy brauzer (Chrome 90+, Firefox 88+, Safari 14+, Edge 90+), kompyuter, planshet yoki smartfon;
– Server uchun: 8 GB RAM, 4 CPU yadrosi, 200 GB SSD, Linux OS (Ubuntu/CentOS).

**Elektron-metodik ta'minotdan foydalanish metodikasi (bosqichlar bo'yicha).** EMT texnologiyaning har bir bosqichida turli maqsadlarda va turli intensivlikda qo'llaniladi[^126]:

*I bosqichda (asosiy-reproduktiv):*
– interaktiv ma'ruzalar – asosiy nazariy materialni o'zlashtirish;
– glossariy – yangi atamalar bilan tanishish;
– video-kutubxona (namunaviy darslar bo'limi) – kuzatish va tahlil;
– dars tahlili moduli (VML) – mezonlar asosida tahlil ko'nikmasi;
– 1-daraja topshiriqlari – reproduktiv ko'nikmalarni mustahkamlash;
– diagnostik testlar – kirish va chiqish.

*II bosqichda (rivojlantiruvchi-produktiv):*
– dars loyihalash simulyatori (VML) – mustaqil loyihalash mashqi;
– pedagogik vaziyatlar simulyatori (VML) – qaror qabul qilish;
– ETR konstruktori (VML) – boshlang'ich ETR yaratish;
– peer assessment moduli – bir-birining ishlarini baholash;
– 2-daraja topshiriqlari – produktiv ko'nikmalar;
– portfolio tizimi – materiallar to'plash, refleksiya;
– mikroo'qitish video-yozuvi va tahlili.

*III bosqichda (ijodiy-kreativ):*
– to'liq elektron kurslar yaratish (Moodle);
– murakkab interaktiv resurslar yaratish (H5P, video-darslar);
– 3-daraja topshiriqlari – kreativ vazifalar;
– portfolio yakunlash va taqdim etish;
– progress monitoring – yakuniy rivojlanish tahlili;
– ilmiy-metodik izlanish uchun resurslar.

**Foydalanuvchilar tajribasi (User Experience – UX).** Tizimni ishlab chiqishda UX dizayn tamoyillariga alohida e'tibor qaratildi[^127]:
– *soddalik* – interfeys intuitiv va tushunarli, ortiqcha murakkablik yo'q;
– *izchillik* – barcha sahifalarda yagona dizayn tili, navigatsiya va rangar sxemasi;
– *teskari aloqa* – har bir foydalanuvchi harakatiga tizim javob beradi (saqlandi, yuborildi, xato);
– *xatolardan himoya* – foydalanuvchi xatosini oldini olish va oson tuzatish imkoniyati;
– *moslashuvchanlik (responsive)* – har qanday qurilmada (kompyuter, planshet, telefon) to'g'ri ishlaydi;
– *qulaylik* – materiallarni tez topish uchun qidiruv, filtrlash, kategoriyalash funksiyalari;
– *accessibility* – nogironligi bo'lgan shaxslar uchun maxsus moslashuvlar (katta shrift, kontrast rejim).

**Elektron-metodik ta'minotni yanada takomillashtirish yo'nalishlari.** Tizimni kelajakda quyidagi yo'nalishlarda takomillashtirish rejalashtirilgan[^128]:

1. *Sun'iy intellekt (AI) integratsiyasi:*
– chatbot-mentor (talabalar savollariga 24/7 avtomatik javob beruvchi AI-assistent);
– dars rejalarini avtomatik tahlil (AI asosida dars rejasi sifatini baholash);
– adaptive testing (AI asosida talaba darajasiga real vaqtda moslashadigan testlar);
– personalizatsiya (AI asosida individual tavsiyalar generatsiya qilish).

2. *Gamifikatsiya elementlarini kuchaytirish:*
– yutuqlar (badges) tizimi – har bir muhim qadam uchun virtual mukofot;
– reyting jadvali (leaderboard) – talabalar o'rtasidagi sog'lom raqobat;
– darajalar (levels) – reproduktiv → produktiv → kreativ;
– progress bar – yakuniy maqsadga nisbatan qancha yo'l bosilganligi vizual ko'rsatiladi.

3. *Mobil ilova yaratish:*
– iOS va Android uchun native mobil ilova;
– offline rejim (internetsi ham ishlash imkoniyati);
– push-notifications (eslatmalar, yangi materiallar haqida xabar);
– mobil qurilmada video ko'rish va test topshirish optimizatsiyasi.

4. *Kontentni kengaytirish va yangilash:*
– yangi video-darslar va simulyatsiya ssenariylarini muntazam qo'shish;
– topshiriqlar bankini boyitish (yangi kkeylar, yangi loyiha mavzulari);
– yangi texnologiyalar (AI, VR, AR) bo'yicha materiallar qo'shish;
– foydalanuvchi fikr-mulohazalari asosida mavjud materiallarni takomillashtirish.

5. *Boshqa OTMlar bilan integratsiya:*
– tizimni boshqa oliy ta'lim muassasalarida ham joriy etish;
– tajriba almashish platformasi (o'qituvchilar o'rtasida metodik materiallar almashish);
– SCORM/xAPI standartlari asosida boshqa LMS tizimlar bilan mos kelish[^129].

**Xulosa.** Ushbu bo'limda bo'lajak informatika o'qituvchilarining metodik tayyorgarligini rivojlantirishning elektron-metodik ta'minoti batafsil tavsiflanadi. Tizim uchta asosiy komponentdan iborat: elektron o'quv-metodik majmua (36 interaktiv ma'ruza, elektron qo'llanma, 180+ topshiriq, 85+ video, glossariy), virtual metodik laboratoriya (dars loyihalash simulyatori, pedagogik vaziyatlar simulyatori, dars tahlili moduli, ETR konstruktori) va baholash-monitoring tizimi (diagnostik testlar, elektron portfolio, peer assessment, progress monitoring). Tizim R.Mayerning multimedia tamoyillari, konstruktivistik ta'lim dizayni va ADDIE modeli asosida yaratilgan. Zamonaviy veb-texnologiyalar (Moodle, Laravel, React.js) qo'llanilgan. Kelajakda sun'iy intellekt, gamifikatsiya va mobil ilova yo'nalishlarida takomillashtirish rejalashtirilgan.

---


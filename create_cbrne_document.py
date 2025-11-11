#!/usr/bin/env python3
"""
Script to create CBRNE (Chemical, Biological, Radioactive, Nuclear, Explosive) 
threat assessment document in DOCX format, similar to military intelligence format
"""

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_cbrne_document():
    """Create comprehensive CBRNE threat assessment document"""
    
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    
    # Title Section
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run('BADAN INTELIJEN STRATEGIS TNI')
    run.bold = True
    run.font.size = Pt(14)
    
    subtitle1 = doc.add_paragraph()
    subtitle1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle1.add_run('KOMANDO LATIHAN')
    run.bold = True
    run.font.size = Pt(12)
    
    subtitle2 = doc.add_paragraph()
    subtitle2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle2.add_run('KK - 1 - IIA – 3 – R - 2024')
    run.bold = True
    run.font.size = Pt(12)
    
    subtitle3 = doc.add_paragraph()
    subtitle3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle3.add_run('LATIHAN PRATUGAS OPERASI INTELSTRAT BAIS TNI')
    run.bold = True
    run.font.size = Pt(12)
    
    subtitle4 = doc.add_paragraph()
    subtitle4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle4.add_run('TAHUN 2025')
    run.bold = True
    run.font.size = Pt(12)
    
    # Main Title
    main_title = doc.add_paragraph()
    main_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = main_title.add_run('ANCAMAN CBRNE')
    run.bold = True
    run.font.size = Pt(14)
    run.underline = True
    
    doc.add_paragraph()
    
    # Reference Information
    ref = doc.add_paragraph()
    ref.add_run('Penunjukan\t:\t\tPeta\t\t:  Indonesia dan Global').font.size = Pt(11)
    
    ref2 = doc.add_paragraph()
    ref2.add_run('Kedar\t\t:  1 : 50.000').font.size = Pt(11)
    
    ref3 = doc.add_paragraph()
    ref3.add_run('Tahun\t\t:  2024').font.size = Pt(11)
    
    ref4 = doc.add_paragraph()
    ref4.add_run('Lembaran\t:  CBRNE/2024/D').font.size = Pt(11)
    
    ref5 = doc.add_paragraph()
    ref5.add_run('Daerah Waktu  :  WIB (GMT + 7)').font.size = Pt(11)
    
    doc.add_paragraph()
    
    # Main Content
    # 1. Situasi Umum
    p1 = doc.add_paragraph()
    p1.add_run('1.\tSituasi Umum Ancaman CBRNE.').bold = True
    
    p1a = doc.add_paragraph()
    p1a.add_run('a.\tPendahuluan.').bold = True
    
    p1a1 = doc.add_paragraph()
    p1a1.add_run('1)\tAncaman CBRNE (Chemical, Biological, Radioactive, Nuclear, and Explosive) merupakan salah satu ancaman asimetris yang paling berbahaya di era modern. Ancaman ini tidak hanya berasal dari negara-negara yang memiliki kemampuan senjata pemusnah massal, tetapi juga dari kelompok teroris, organisasi kriminal transnasional, dan aktor non-negara lainnya. Perkembangan teknologi dan kemudahan akses informasi telah meningkatkan risiko proliferasi bahan-bahan CBRNE yang dapat digunakan untuk tujuan destruktif.')
    
    p1a2 = doc.add_paragraph()
    p1a2.add_run('2)\tIndonesia sebagai negara kepulauan terbesar di dunia dengan posisi strategis di persimpangan jalur perdagangan internasional, menghadapi tantangan khusus dalam mengantisipasi dan menanggulangi ancaman CBRNE. Kepadatan penduduk di kota-kota besar, infrastruktur kritis seperti pelabuhan, bandara, dan fasilitas industri, serta keberadaan reaktor nuklir untuk penelitian dan pembangkit listrik, menjadikan Indonesia sebagai target potensial serangan CBRNE.')
    
    p1a3 = doc.add_paragraph()
    p1a3.add_run('3)\tPerkembangan global menunjukkan peningkatan insiden terkait CBRNE, baik yang disengaja maupun tidak disengaja. Kasus penggunaan agen kimia di Suriah, insiden radiologi di berbagai negara, serta ancaman terorisme nuklir yang terus menjadi perhatian komunitas internasional, menunjukkan urgensi kesiapsiagaan nasional dalam menghadapi ancaman ini.')
    
    # Chemical Threats
    p1b = doc.add_paragraph()
    p1b.add_run('b.\tAncaman Kimia (Chemical).').bold = True
    
    p1b1 = doc.add_paragraph()
    p1b1.add_run('1)\tAgen Kimia Militer.')
    
    p1b1a = doc.add_paragraph()
    p1b1a.add_run('\t\ta)\tAgen Saraf (Nerve Agents). Sarin (GB), Soman (GD), Tabun (GA), VX, dan Novichok merupakan agen saraf yang paling mematikan. Agen-agen ini bekerja dengan menghambat enzim acetylcholinesterase, menyebabkan akumulasi acetylcholine yang berlebihan di sistem saraf, mengakibatkan kejang, kelumpuhan, dan kematian dalam hitungan menit. Kasus penggunaan Sarin di Tokyo (1995) oleh kultus Aum Shinrikyo dan di Suriah (2013, 2017) menunjukkan dampak devastatif dari agen ini. Novichok, agen saraf generasi keempat yang dikembangkan Uni Soviet, digunakan dalam upaya pembunuhan Sergei Skripal di Inggris (2018) dan Alexei Navalny di Rusia (2020).')
    
    p1b1b = doc.add_paragraph()
    p1b1b.add_run('\t\tb)\tAgen Blister (Vesicant Agents). Mustard gas (sulfur mustard, HD), Lewisite, dan Phosgene Oxime menyebabkan luka bakar kimia yang parah pada kulit, mata, dan saluran pernapasan. Mustard gas digunakan secara luas dalam Perang Dunia I dan baru-baru ini di Suriah. Efeknya tertunda (2-24 jam) tetapi menyebabkan kerusakan jaringan yang parah dan permanen.')
    
    p1b1c = doc.add_paragraph()
    p1b1c.add_run('\t\tc)\tAgen Pencekik (Choking Agents). Chlorine, Phosgene, dan Diphosgene menyerang sistem pernapasan, menyebabkan edema paru yang fatal. Chlorine mudah didapat dan telah digunakan oleh ISIS di Irak dan Suriah. Phosgene 10 kali lebih beracun dari chlorine dan digunakan dalam Perang Dunia I.')
    
    p1b1d = doc.add_paragraph()
    p1b1d.add_run('\t\td)\tAgen Darah (Blood Agents). Hydrogen Cyanide (AC) dan Cyanogen Chloride (CK) menghambat respirasi seluler dengan memblokir cytochrome oxidase, menyebabkan kematian sel akibat kekurangan oksigen. Efeknya sangat cepat tetapi memerlukan konsentrasi tinggi.')
    
    p1b2 = doc.add_paragraph()
    p1b2.add_run('2)\tBahan Kimia Industri Beracun (Toxic Industrial Chemicals - TIC).')
    
    p1b2a = doc.add_paragraph()
    p1b2a.add_run('\t\ta)\tAmmonia (NH3) digunakan luas dalam industri pupuk, refrigerasi, dan manufaktur. Paparan dapat menyebabkan luka bakar kimia, edema paru, dan kematian. Indonesia memiliki banyak pabrik pupuk yang menyimpan ammonia dalam jumlah besar.')
    
    p1b2b = doc.add_paragraph()
    p1b2b.add_run('\t\tb)\tChlorine (Cl2) digunakan dalam pengolahan air, pemutih, dan industri kimia. Mudah didapat dan telah digunakan dalam serangan teroris. Paparan menyebabkan iritasi parah pada mata dan saluran pernapasan.')
    
    p1b2c = doc.add_paragraph()
    p1b2c.add_run('\t\tc)\tSulfur Dioxide (SO2) dari industri peleburan logam dan pembangkit listrik. Paparan tinggi menyebabkan bronkospasme dan edema paru.')
    
    p1b2d = doc.add_paragraph()
    p1b2d.add_run('\t\td)\tHydrogen Sulfide (H2S) dari industri minyak dan gas, pengolahan limbah. Sangat beracun, menyebabkan kelumpuhan sistem pernapasan dan kematian mendadak.')
    
    p1b2e = doc.add_paragraph()
    p1b2e.add_run('\t\te)\tHydrogen Fluoride (HF) dari industri petrokimia dan pemurnian minyak. Menyebabkan luka bakar kimia yang sangat parah dan dapat menembus kulit, merusak tulang.')
    
    p1b3 = doc.add_paragraph()
    p1b3.add_run('3)\tAncaman di Indonesia.')
    
    p1b3a = doc.add_paragraph()
    p1b3a.add_run('\t\ta)\tIndonesia memiliki lebih dari 500 fasilitas industri kimia yang menyimpan dan menggunakan bahan kimia berbahaya dalam jumlah besar. Kawasan industri di Cilegon, Gresik, Tuban, dan Bontang merupakan area berisiko tinggi.')
    
    p1b3b = doc.add_paragraph()
    p1b3b.add_run('\t\tb)\tJalur transportasi bahan kimia berbahaya melalui jalan raya, kereta api, dan kapal laut meningkatkan risiko kecelakaan atau sabotase. Pelabuhan Tanjung Priok, Tanjung Perak, dan Belawan menangani volume besar bahan kimia berbahaya.')
    
    p1b3c = doc.add_paragraph()
    p1b3c.add_run('\t\tc)\tKemampuan kelompok teroris domestik seperti Jamaah Islamiyah (JI) dan Jamaah Ansharut Daulah (JAD) untuk mengakses atau memproduksi bahan kimia berbahaya menjadi perhatian serius. Penangkapan teroris dengan bahan kimia untuk pembuatan bom telah terjadi beberapa kali.')
    
    p1b3d = doc.add_paragraph()
    p1b3d.add_run('\t\td)\tRegulasi dan pengawasan terhadap bahan kimia berbahaya masih perlu ditingkatkan. Banyak fasilitas industri yang belum memiliki sistem keamanan dan tanggap darurat yang memadai.')
    
    # Biological Threats
    p1c = doc.add_paragraph()
    p1c.add_run('c.\tAncaman Biologi (Biological).').bold = True
    
    p1c1 = doc.add_paragraph()
    p1c1.add_run('1)\tAgen Biologi Kategori A (Prioritas Tertinggi).')
    
    p1c1a = doc.add_paragraph()
    p1c1a.add_run('\t\ta)\tAnthrax (Bacillus anthracis). Bakteri pembentuk spora yang sangat tahan terhadap kondisi lingkungan ekstrem. Dapat disebarkan melalui udara (inhalasi), kontak kulit, atau pencernaan. Anthrax inhalasi memiliki tingkat kematian hingga 90% jika tidak diobati. Serangan anthrax melalui surat di AS (2001) menewaskan 5 orang dan menginfeksi 17 lainnya, menyebabkan kepanikan massal dan kerugian ekonomi miliaran dollar.')
    
    p1c1b = doc.add_paragraph()
    p1c1b.add_run('\t\tb)\tSmallpox (Variola virus). Virus yang telah dieradikasi secara global (1980) tetapi sampel masih disimpan di laboratorium di AS dan Rusia. Sangat menular dengan tingkat kematian 30%. Populasi dunia saat ini sebagian besar tidak memiliki kekebalan karena vaksinasi dihentikan. Pelepasan smallpox dapat menyebabkan pandemi global yang devastatif.')
    
    p1c1c = doc.add_paragraph()
    p1c1c.add_run('\t\tc)\tPlague (Yersinia pestis). Bakteri penyebab wabah pes yang membunuh jutaan orang sepanjang sejarah. Bentuk pneumonic plague dapat menyebar antar manusia melalui droplet pernapasan dengan tingkat kematian mendekati 100% jika tidak diobati dalam 24 jam. Dapat dikembangkan sebagai senjata biologi aerosol.')
    
    p1c1d = doc.add_paragraph()
    p1c1d.add_run('\t\td)\tBotulinum Toxin (Clostridium botulinum). Toksin paling mematikan yang diketahui, 100.000 kali lebih beracun dari sarin. Dosis letal hanya 1 mikrogram per kilogram berat badan. Menyebabkan kelumpuhan otot progresif dan kematian akibat gagal napas. Irak memproduksi 19.000 liter botulinum toxin untuk senjata biologi sebelum Perang Teluk.')
    
    p1c1e = doc.add_paragraph()
    p1c1e.add_run('\t\te)\tTularemia (Francisella tularensis). Bakteri yang sangat infeksius, hanya 10-50 organisme dapat menyebabkan penyakit. Dapat disebarkan melalui aerosol. Tingkat kematian 5-15% jika tidak diobati. Dikembangkan sebagai senjata biologi oleh AS dan Uni Soviet selama Perang Dingin.')
    
    p1c1f = doc.add_paragraph()
    p1c1f.add_run('\t\tf)\tViral Hemorrhagic Fevers (VHF). Termasuk Ebola, Marburg, Lassa, dan Crimean-Congo hemorrhagic fever. Menyebabkan demam tinggi, perdarahan internal dan eksternal, dan kegagalan organ multipel. Ebola memiliki tingkat kematian hingga 90%. Wabah Ebola di Afrika Barat (2014-2016) menewaskan lebih dari 11.000 orang.')
    
    p1c2 = doc.add_paragraph()
    p1c2.add_run('2)\tAgen Biologi Kategori B (Prioritas Sedang).')
    
    p1c2a = doc.add_paragraph()
    p1c2a.add_run('\t\ta)\tBrucellosis (Brucella species). Penyakit zoonosis yang dapat disebarkan melalui aerosol. Menyebabkan demam berulang, kelemahan, dan komplikasi jangka panjang. Tingkat kematian rendah tetapi menyebabkan disabilitas signifikan.')
    
    p1c2b = doc.add_paragraph()
    p1c2b.add_run('\t\tb)\tQ Fever (Coxiella burnetii). Sangat infeksius, satu organisme dapat menyebabkan infeksi. Dapat bertahan lama di lingkungan. Menyebabkan pneumonia dan hepatitis. Dikembangkan sebagai senjata biologi oleh beberapa negara.')
    
    p1c2c = doc.add_paragraph()
    p1c2c.add_run('\t\tc)\tRicin (dari biji jarak). Toksin protein yang sangat beracun. Tidak ada antidot spesifik. Dapat disebarkan melalui makanan, air, atau aerosol. Digunakan dalam pembunuhan Georgi Markov (1978) dan ditemukan dalam beberapa plot teroris.')
    
    p1c2d = doc.add_paragraph()
    p1c2d.add_run('\t\td)\tStaphylococcal Enterotoxin B (SEB). Toksin yang menyebabkan keracunan makanan parah. Dapat disebarkan melalui aerosol menyebabkan sindrom syok toksik. Dikembangkan sebagai agen incapacitating oleh militer AS.')
    
    p1c2e = doc.add_paragraph()
    p1c2e.add_run('\t\te)\tTyphus (Rickettsia prowazekii). Disebarkan melalui kutu, tetapi dapat dikembangkan untuk penyebaran aerosol. Menyebabkan demam tinggi, ruam, dan komplikasi neurologis.')
    
    p1c3 = doc.add_paragraph()
    p1c3.add_run('3)\tPandemi dan Emerging Infectious Diseases.')
    
    p1c3a = doc.add_paragraph()
    p1c3a.add_run('\t\ta)\tCOVID-19 (SARS-CoV-2). Pandemi global yang dimulai 2019 telah menewaskan lebih dari 7 juta orang di seluruh dunia. Menunjukkan kerentanan sistem kesehatan global terhadap penyakit menular baru. Varian baru terus muncul dengan transmisibilitas dan virulensi yang berbeda.')
    
    p1c3b = doc.add_paragraph()
    p1c3b.add_run('\t\tb)\tAvian Influenza (H5N1, H7N9). Virus flu burung dengan tingkat kematian tinggi (50-60%) pada manusia. Saat ini transmisi antar manusia terbatas, tetapi mutasi dapat menyebabkan pandemi global. Indonesia merupakan salah satu negara dengan kasus H5N1 tertinggi di dunia.')
    
    p1c3c = doc.add_paragraph()
    p1c3c.add_run('\t\tc)\tNipah Virus. Virus zoonosis dari kelelawar dengan tingkat kematian 40-75%. Dapat menyebar antar manusia. Wabah terjadi di Malaysia, Singapura, Bangladesh, dan India. Belum ada vaksin atau pengobatan spesifik.')
    
    p1c3d = doc.add_paragraph()
    p1c3d.add_run('\t\td)\tMonkeypox (Mpox). Virus yang menyebar global sejak 2022. Meskipun tingkat kematian relatif rendah (1-10%), penyebarannya yang cepat menunjukkan kerentanan terhadap penyakit zoonosis.')
    
    p1c4 = doc.add_paragraph()
    p1c4.add_run('4)\tAncaman Bioterorisme di Indonesia.')
    
    p1c4a = doc.add_paragraph()
    p1c4a.add_run('\t\ta)\tIndonesia memiliki banyak laboratorium penelitian biologi, termasuk BSL-3 (Biosafety Level 3) yang menangani patogen berbahaya. Keamanan laboratorium dan biosecurity perlu terus ditingkatkan untuk mencegah pencurian atau penyalahgunaan agen biologi.')
    
    p1c4b = doc.add_paragraph()
    p1c4b.add_run('\t\tb)\tKeanekaragaman hayati Indonesia yang tinggi termasuk reservoir alami berbagai patogen zoonosis. Deforestasi dan perubahan penggunaan lahan meningkatkan risiko spillover penyakit dari hewan ke manusia.')
    
    p1c4c = doc.add_paragraph()
    p1c4c.add_run('\t\tc)\tKapasitas deteksi dini dan respons terhadap wabah penyakit masih perlu ditingkatkan, terutama di daerah terpencil. Sistem surveilans epidemiologi perlu diperkuat.')
    
    p1c4d = doc.add_paragraph()
    p1c4d.add_run('\t\td)\tKemampuan diagnostik laboratorium untuk agen biologi berbahaya masih terbatas. Hanya beberapa laboratorium yang memiliki kapasitas untuk mendeteksi dan mengidentifikasi agen biologi kategori A.')
    
    # Radioactive Threats
    p1d = doc.add_paragraph()
    p1d.add_run('d.\tAncaman Radioaktif (Radioactive).').bold = True
    
    p1d1 = doc.add_paragraph()
    p1d1.add_run('1)\tSumber Radiasi dan Material Radioaktif.')
    
    p1d1a = doc.add_paragraph()
    p1d1a.add_run('\t\ta)\tCesium-137 (Cs-137). Isotop radioaktif yang banyak digunakan dalam peralatan medis (terapi radiasi), industri (pengukur ketebalan, sterilisasi), dan penelitian. Memancarkan radiasi gamma yang kuat. Insiden Goiania, Brasil (1987) dimana Cs-137 dari peralatan medis yang ditinggalkan menyebabkan 4 kematian dan kontaminasi ratusan orang, menunjukkan bahaya material ini.')
    
    p1d1b = doc.add_paragraph()
    p1d1b.add_run('\t\tb)\tCobalt-60 (Co-60). Digunakan dalam terapi radiasi kanker, sterilisasi medis, dan radiografi industri. Memancarkan radiasi gamma energi tinggi. Mudah didapat dari fasilitas medis dan industri. Kasus pencurian Co-60 di Meksiko (2013) menunjukkan kerentanan keamanan sumber radioaktif.')
    
    p1d1c = doc.add_paragraph()
    p1d1c.add_run('\t\tc)\tStrontium-90 (Sr-90). Produk fisi nuklir yang memancarkan radiasi beta. Dapat diserap tubuh menggantikan kalsium dalam tulang, menyebabkan kanker tulang dan leukemia. Ditemukan dalam limbah nuklir dan reaktor nuklir yang ditutup.')
    
    p1d1d = doc.add_paragraph()
    p1d1d.add_run('\t\td)\tIridium-192 (Ir-192). Digunakan dalam radiografi industri untuk inspeksi las dan struktur. Memancarkan radiasi gamma. Sumber yang hilang atau dicuri dapat digunakan untuk RDD. Banyak digunakan di industri minyak dan gas Indonesia.')
    
    p1d1e = doc.add_paragraph()
    p1d1e.add_run('\t\te)\tAmericium-241 (Am-241). Digunakan dalam detektor asap dan peralatan pengukur industri. Memancarkan radiasi alpha dan gamma. Meskipun aktivitas per unit rendah, akumulasi dari banyak detektor asap dapat menciptakan sumber signifikan.')
    
    p1d1f = doc.add_paragraph()
    p1d1f.add_run('\t\tf)\tPlutonium-238 (Pu-238). Digunakan dalam radioisotope thermoelectric generators (RTG) untuk satelit dan peralatan remote. Memancarkan radiasi alpha dan panas. Sangat beracun jika terhirup atau tertelan.')
    
    p1d2 = doc.add_paragraph()
    p1d2.add_run('2)\tRadiological Dispersal Device (RDD) - "Dirty Bomb".')
    
    p1d2a = doc.add_paragraph()
    p1d2a.add_run('\t\ta)\tRDD menggabungkan bahan peledak konvensional dengan material radioaktif untuk menyebarkan kontaminasi radiasi. Tujuan utama adalah menciptakan kepanikan, kontaminasi area, dan gangguan ekonomi daripada korban jiwa massal.')
    
    p1d2b = doc.add_paragraph()
    p1d2b.add_run('\t\tb)\tDampak RDD tergantung pada jenis dan jumlah material radioaktif, jenis peledak, lokasi serangan, dan kondisi cuaca. Serangan di area urban padat dapat menyebabkan kontaminasi luas yang memerlukan dekontaminasi mahal dan evakuasi jangka panjang.')
    
    p1d2c = doc.add_paragraph()
    p1d2c.add_run('\t\tc)\tMaterial radioaktif untuk RDD relatif mudah didapat dari fasilitas medis, industri, atau penelitian yang keamanannya lemah. Kelompok teroris seperti Al-Qaeda dan ISIS telah menunjukkan minat dalam mengembangkan RDD.')
    
    p1d2d = doc.add_paragraph()
    p1d2d.add_run('\t\td)\tDampak psikologis dan ekonomi RDD dapat sangat besar. Dekontaminasi area urban dapat memakan waktu bertahun-tahun dan biaya miliaran dollar. Kepanikan publik dan gangguan ekonomi dapat melebihi dampak radiologis aktual.')
    
    p1d3 = doc.add_paragraph()
    p1d3.add_run('3)\tAncaman terhadap Fasilitas Nuklir.')
    
    p1d3a = doc.add_paragraph()
    p1d3a.add_run('\t\ta)\tReaktor Penelitian. Indonesia memiliki tiga reaktor penelitian: RSG-GAS (30 MW) di Serpong, TRIGA 2000 (2 MW) di Bandung, dan Kartini (100 kW) di Yogyakarta. Reaktor-reaktor ini menggunakan bahan bakar uranium yang dapat menjadi target sabotase atau pencurian.')
    
    p1d3b = doc.add_paragraph()
    p1d3b.add_run('\t\tb)\tFasilitas Medis dan Industri. Lebih dari 1.000 fasilitas di Indonesia menggunakan sumber radiasi untuk terapi kanker, sterilisasi, radiografi industri, dan penelitian. Keamanan fisik dan accounting material radioaktif di banyak fasilitas masih perlu ditingkatkan.')
    
    p1d3c = doc.add_paragraph()
    p1d3c.add_run('\t\tc)\tTransportasi Material Radioaktif. Pengiriman sumber radioaktif untuk medis dan industri melalui jalan raya, kereta api, dan udara meningkatkan risiko kecelakaan atau pencurian. Regulasi dan pengawasan transportasi material radioaktif perlu diperkuat.')
    
    p1d3d = doc.add_paragraph()
    p1d3d.add_run('\t\td)\tLimbah Radioaktif. Pengelolaan dan penyimpanan limbah radioaktif dari fasilitas medis, industri, dan penelitian memerlukan keamanan jangka panjang. Fasilitas penyimpanan limbah radioaktif di Serpong perlu pengamanan yang ketat.')
    
    p1d4 = doc.add_paragraph()
    p1d4.add_run('4)\tKapasitas Deteksi dan Respons.')
    
    p1d4a = doc.add_paragraph()
    p1d4a.add_run('\t\ta)\tBANTEN (Badan Tenaga Nuklir Nasional) bertanggung jawab atas regulasi dan pengawasan keselamatan nuklir dan radiasi di Indonesia. Kapasitas inspeksi dan enforcement perlu terus ditingkatkan.')
    
    p1d4b = doc.add_paragraph()
    p1d4b.add_run('\t\tb)\tSistem deteksi radiasi di pelabuhan, bandara, dan perbatasan masih terbatas. Investasi dalam radiation portal monitors dan pelatihan petugas diperlukan untuk mencegah penyelundupan material radioaktif.')
    
    p1d4c = doc.add_paragraph()
    p1d4c.add_run('\t\tc)\tKapasitas respons darurat radiologi perlu diperkuat, termasuk pelatihan first responders, ketersediaan peralatan deteksi dan dekontaminasi, serta protokol respons yang jelas.')
    
    p1d4d = doc.add_paragraph()
    p1d4d.add_run('\t\td)\tKerja sama internasional melalui IAEA (International Atomic Energy Agency) dalam nuclear security dan radiological emergency response perlu terus ditingkatkan.')
    
    # Nuclear Threats
    p1e = doc.add_paragraph()
    p1e.add_run('e.\tAncaman Nuklir (Nuclear).').bold = True
    
    p1e1 = doc.add_paragraph()
    p1e1.add_run('1)\tProliferasi Senjata Nuklir Global.')
    
    p1e1a = doc.add_paragraph()
    p1e1a.add_run('\t\ta)\tNegara Pemilik Senjata Nuklir. Sembilan negara saat ini memiliki senjata nuklir: AS (5.428 hulu ledak), Rusia (5.977), China (350), Prancis (290), Inggris (225), Pakistan (165), India (160), Israel (90), dan Korea Utara (30-40). Total terdapat sekitar 12.700 hulu ledak nuklir di dunia, dengan 3.700 dalam status operasional.')
    
    p1e1b = doc.add_paragraph()
    p1e1b.add_run('\t\tb)\tProgram Nuklir Korea Utara. Korea Utara telah melakukan 6 uji coba nuklir (2006-2017) dan terus mengembangkan kemampuan rudal balistik antarbenua (ICBM) yang dapat mencapai AS. Kemampuan miniaturisasi hulu ledak nuklir untuk dipasang pada rudal terus meningkat. Ancaman terhadap Korea Selatan, Jepang, dan kepentingan AS di kawasan tetap tinggi.')
    
    p1e1c = doc.add_paragraph()
    p1e1c.add_run('\t\tc)\tProgram Nuklir Iran. Iran telah meningkatkan pengayaan uranium hingga 60% (weapons-grade adalah 90%), jauh melebihi kebutuhan sipil. Stok uranium yang diperkaya terus bertambah. Meskipun Iran menyatakan program nuklirnya untuk tujuan damai, kekhawatiran internasional tentang weaponization tetap tinggi. Ketegangan dengan Israel dan AS meningkatkan risiko konflik regional.')
    
    p1e1d = doc.add_paragraph()
    p1e1d.add_run('\t\td)\tModernisasi Arsenal Nuklir. AS, Rusia, dan China sedang memodernisasi arsenal nuklir mereka dengan sistem delivery baru, hulu ledak yang lebih akurat, dan kemampuan hypersonic. Perlombaan senjata nuklir baru meningkatkan risiko konflik dan kecelakaan.')
    
    p1e1e = doc.add_paragraph()
    p1e1e.add_run('\t\te)\tErosi Rezim Kontrol Senjata. Treaty on the Prohibition of Nuclear Weapons (TPNW) belum diratifikasi oleh negara pemilik senjata nuklir. Intermediate-Range Nuclear Forces (INF) Treaty berakhir (2019). New START Treaty antara AS-Rusia diperpanjang hingga 2026 tetapi masa depannya tidak pasti. Erosi rezim kontrol senjata meningkatkan risiko proliferasi dan konflik nuklir.')
    
    p1e2 = doc.add_paragraph()
    p1e2.add_run('2)\tTerorisme Nuklir.')
    
    p1e2a = doc.add_paragraph()
    p1e2a.add_run('\t\ta)\tAncaman Akuisisi Material Fisil. Highly Enriched Uranium (HEU) dan plutonium yang diperlukan untuk membuat senjata nuklir masih tersimpan di ratusan lokasi di seluruh dunia, beberapa dengan keamanan yang tidak memadai. Pencurian atau pembelian ilegal material fisil oleh kelompok teroris merupakan ancaman serius.')
    
    p1e2b = doc.add_paragraph()
    p1e2b.add_run('\t\tb)\tImprovised Nuclear Device (IND). Kelompok teroris dengan akses ke material fisil dan keahlian teknis dapat membuat IND sederhana. Meskipun yield mungkin rendah (beberapa kiloton), dampaknya di area urban akan devastatif. Serangan IND di kota besar dapat menewaskan ratusan ribu orang dan menyebabkan kerugian ekonomi triliunan dollar.')
    
    p1e2c = doc.add_paragraph()
    p1e2c.add_run('\t\tc)\tKelompok Teroris dan Minat Nuklir. Al-Qaeda telah menyatakan minat dalam memperoleh senjata nuklir sejak 1990-an. Dokumen yang ditemukan di Afghanistan menunjukkan upaya untuk mengembangkan kemampuan nuklir. ISIS juga menunjukkan minat dalam material radioaktif dan nuklir.')
    
    p1e2d = doc.add_paragraph()
    p1e2d.add_run('\t\td)\tInsider Threat. Ancaman dari orang dalam (insider) di fasilitas nuklir yang memiliki akses ke material fisil atau informasi sensitif merupakan kekhawatiran serius. Program personnel reliability dan security culture perlu diperkuat.')
    
    p1e3 = doc.add_paragraph()
    p1e3.add_run('3)\tKecelakaan Nuklir.')
    
    p1e3a = doc.add_paragraph()
    p1e3a.add_run('\t\ta)\tThree Mile Island (1979). Kecelakaan reaktor nuklir di Pennsylvania, AS, menyebabkan partial meltdown. Meskipun tidak ada korban jiwa langsung, insiden ini mengubah persepsi publik tentang keselamatan nuklir.')
    
    p1e3b = doc.add_paragraph()
    p1e3b.add_run('\t\tb)\tChernobyl (1986). Kecelakaan terburuk dalam sejarah energi nuklir sipil. Ledakan dan kebakaran di reaktor Ukraina (saat itu bagian Uni Soviet) melepaskan material radioaktif 400 kali lebih banyak dari bom Hiroshima. 31 orang meninggal langsung, ribuan kasus kanker tiroid, dan area seluas 2.600 km² menjadi zona eksklusi permanen.')
    
    p1e3c = doc.add_paragraph()
    p1e3c.add_run('\t\tc)\tFukushima (2011). Gempa bumi dan tsunami di Jepang menyebabkan meltdown tiga reaktor nuklir. Lebih dari 150.000 orang dievakuasi. Dekontaminasi dan decommissioning diperkirakan memakan waktu 30-40 tahun dengan biaya lebih dari $200 miliar.')
    
    p1e3d = doc.add_paragraph()
    p1e3d.add_run('\t\td)\tPelajaran untuk Indonesia. Meskipun Indonesia belum memiliki pembangkit listrik tenaga nuklir (PLTN), rencana pembangunan PLTN di masa depan memerlukan pertimbangan serius tentang keselamatan, terutama mengingat Indonesia berada di zona seismik aktif dan rawan tsunami.')
    
    p1e4 = doc.add_paragraph()
    p1e4.add_run('4)\tAncaman Nuklir Regional terhadap Indonesia.')
    
    p1e4a = doc.add_paragraph()
    p1e4a.add_run('\t\ta)\tFallout Radioaktif. Konflik nuklir di kawasan Asia (misalnya antara India-Pakistan atau melibatkan Korea Utara) dapat menyebabkan fallout radioaktif yang mencapai Indonesia tergantung arah angin dan cuaca.')
    
    p1e4b = doc.add_paragraph()
    p1e4b.add_run('\t\tb)\tGangguan Ekonomi Global. Konflik nuklir atau kecelakaan nuklir besar di negara lain akan menyebabkan gangguan ekonomi global yang signifikan, mempengaruhi perdagangan, investasi, dan stabilitas ekonomi Indonesia.')
    
    p1e4c = doc.add_paragraph()
    p1e4c.add_run('\t\tc)\tGelombang Pengungsi. Konflik nuklir atau kecelakaan nuklir besar di negara tetangga dapat menyebabkan gelombang pengungsi massal ke Indonesia, menciptakan krisis kemanusiaan dan keamanan.')
    
    p1e4d = doc.add_paragraph()
    p1e4d.add_run('\t\td)\tEMP (Electromagnetic Pulse). Ledakan nuklir di atmosfer atas dapat menghasilkan EMP yang merusak infrastruktur elektronik dan listrik dalam radius ratusan kilometer, melumpuhkan komunikasi, transportasi, dan sistem kritis lainnya.')
    
    # Explosive Threats
    p1f = doc.add_paragraph()
    p1f.add_run('f.\tAncaman Bahan Peledak (Explosive).').bold = True
    
    p1f1 = doc.add_paragraph()
    p1f1.add_run('1)\tBahan Peledak Konvensional.')
    
    p1f1a = doc.add_paragraph()
    p1f1a.add_run('\t\ta)\tBahan Peledak Militer. TNT (Trinitrotoluene), RDX (Cyclotrimethylenetrinitramine), PETN (Pentaerythritol tetranitrate), C-4 (Composition C-4), dan Semtex merupakan bahan peledak militer yang sangat kuat dan stabil. Dapat dicuri dari gudang militer atau dibeli di pasar gelap. Digunakan dalam serangan teroris besar seperti Bom Bali (2002, 2005).')
    
    p1f1b = doc.add_paragraph()
    p1f1b.add_run('\t\tb)\tBahan Peledak Komersial. ANFO (Ammonium Nitrate Fuel Oil), dynamite, dan emulsion explosives digunakan dalam pertambangan, konstruksi, dan demolisi. Indonesia memiliki industri pertambangan besar yang menggunakan bahan peledak dalam jumlah signifikan. Keamanan penyimpanan dan transportasi bahan peledak komersial perlu pengawasan ketat.')
    
    p1f1c = doc.add_paragraph()
    p1f1c.add_run('\t\tc)\tAmmonium Nitrate. Pupuk yang dapat digunakan sebagai bahan peledak. Digunakan dalam serangan Oklahoma City (1995) yang menewaskan 168 orang dan ledakan Beirut (2020) yang menewaskan lebih dari 200 orang. Indonesia adalah produsen dan pengguna pupuk ammonium nitrate yang besar, memerlukan regulasi ketat untuk mencegah penyalahgunaan.')
    
    p1f2 = doc.add_paragraph()
    p1f2.add_run('2)\tImprovised Explosive Devices (IED).')
    
    p1f2a = doc.add_paragraph()
    p1f2a.add_run('\t\ta)\tIED Berbasis Pupuk. Menggunakan ammonium nitrate atau urea nitrate yang mudah didapat. Dapat dibuat dengan pengetahuan kimia dasar. Digunakan dalam banyak serangan teroris di Indonesia.')
    
    p1f2b = doc.add_paragraph()
    p1f2b.add_run('\t\tb)\tIED Berbasis Peroksida. TATP (Triacetone Triperoxide) dan HMTD (Hexamethylene Triperoxide Diamine) dapat dibuat dari bahan kimia rumah tangga. Sangat sensitif dan tidak stabil, tetapi kuat. Digunakan dalam serangan London (2005), Paris (2015), dan Brussels (2016).')
    
    p1f2c = doc.add_paragraph()
    p1f2c.add_run('\t\tc)\tPressure Cooker Bombs. IED sederhana menggunakan panci presto diisi dengan bahan peledak dan shrapnel. Digunakan dalam serangan Boston Marathon (2013). Mudah dibuat dengan instruksi online.')
    
    p1f2d = doc.add_paragraph()
    p1f2d.add_run('\t\td)\tVehicle-Borne IED (VBIED). Kendaraan diisi dengan bahan peledak dalam jumlah besar. Dapat menyebabkan kerusakan masif. Digunakan dalam serangan Bom Bali I (2002) dan banyak serangan di Timur Tengah.')
    
    p1f2e = doc.add_paragraph()
    p1f2e.add_run('\t\te)\tSuicide IED. Bahan peledak yang dikenakan oleh pelaku bom bunuh diri. Sulit dideteksi dan dicegah. Digunakan dalam banyak serangan teroris di Indonesia, termasuk serangan Gereja Surabaya (2018) dan Mapolrestabes Medan (2019).')
    
    p1f3 = doc.add_paragraph()
    p1f3.add_run('3)\tPrecursor Chemicals dan Dual-Use Materials.')
    
    p1f3a = doc.add_paragraph()
    p1f3a.add_run('\t\ta)\tAmmonium Nitrate. Pupuk yang juga bahan peledak. Regulasi penjualan dan distribusi perlu diperkuat. Sistem tracking dan monitoring pengguna perlu diimplementasikan.')
    
    p1f3b = doc.add_paragraph()
    p1f3b.add_run('\t\tb)\tHydrogen Peroxide. Digunakan dalam pemutih, disinfektan, dan industri. Konsentrasi tinggi (>30%) dapat digunakan untuk membuat TATP. Penjualan konsentrasi tinggi perlu diregulasi.')
    
    p1f3c = doc.add_paragraph()
    p1f3c.add_run('\t\tc)\tAcetone dan Asam Sulfat. Bahan kimia umum yang digunakan dalam pembuatan TATP. Penjualan dalam jumlah besar perlu dipantau.')
    
    p1f3d = doc.add_paragraph()
    p1f3d.add_run('\t\td)\tNitric Acid dan Glycerin. Dapat digunakan untuk membuat nitroglycerin. Penjualan perlu regulasi dan monitoring.')
    
    p1f4 = doc.add_paragraph()
    p1f4.add_run('4)\tAncaman Terorisme Bom di Indonesia.')
    
    p1f4a = doc.add_paragraph()
    p1f4a.add_run('\t\ta)\tSejarah Serangan. Indonesia mengalami serangkaian serangan bom teroris: Bom Bali I (2002, 202 korban tewas), Bom JW Marriott (2003), Bom Kedubes Australia (2004), Bom Bali II (2005), Bom JW Marriott dan Ritz-Carlton (2009), Bom Thamrin (2016), Bom Kampung Melayu (2017), Bom Gereja Surabaya (2018), Bom Mapolrestabes Medan (2019), Bom Gereja Katedral Makassar (2021).')
    
    p1f4b = doc.add_paragraph()
    p1f4b.add_run('\t\tb)\tKelompok Teroris. Jamaah Islamiyah (JI), Jamaah Ansharut Daulah (JAD), Mujahidin Indonesia Timur (MIT), dan sel-sel ISIS di Indonesia memiliki kemampuan membuat dan menggunakan IED. Meskipun banyak pemimpin telah ditangkap atau tewas, regenerasi dan radikalisasi terus terjadi.')
    
    p1f4c = doc.add_paragraph()
    p1f4c.add_run('\t\tc)\tTarget Potensial. Tempat ibadah, fasilitas pemerintah, kantor polisi, instalasi militer, hotel, pusat perbelanjaan, transportasi publik, dan lokasi berkumpulnya orang asing merupakan target potensial serangan bom.')
    
    p1f4d = doc.add_paragraph()
    p1f4d.add_run('\t\td)\tRadikalisasi Online. Internet dan media sosial memfasilitasi radikalisasi, rekrutmen, dan penyebaran pengetahuan pembuatan bom. Majalah online seperti "Inspire" (Al-Qaeda) dan "Rumiyah" (ISIS) memberikan instruksi detail pembuatan IED.')
    
    p1f4e = doc.add_paragraph()
    p1f4e.add_run('\t\te)\tLone Wolf dan Small Cell Attacks. Tren serangan oleh individu atau kelompok kecil yang terinspirasi ISIS tetapi tidak memiliki koneksi operasional langsung. Sulit dideteksi karena tidak ada komunikasi dengan organisasi teroris yang dapat diintersep.')
    
    # Integrated Threats
    p2 = doc.add_paragraph()
    p2.add_run('2.\tAncaman Terintegrasi dan Skenario Hybrid.').bold = True
    
    p2a = doc.add_paragraph()
    p2a.add_run('a.\tCBRNE Hybrid Attack.')
    
    p2a1 = doc.add_paragraph()
    p2a1.add_run('1)\tKombinasi bahan peledak dengan material kimia, biologi, atau radioaktif dapat meningkatkan dampak serangan secara eksponensial. RDD (dirty bomb) adalah contoh kombinasi explosive dan radioactive.')
    
    p2a2 = doc.add_paragraph()
    p2a2.add_run('2)\tSerangan terhadap fasilitas industri kimia atau nuklir menggunakan bahan peledak dapat menyebabkan pelepasan material berbahaya dalam skala besar, menciptakan bencana CBRNE.')
    
    p2a3 = doc.add_paragraph()
    p2a3.add_run('3)\tPenggunaan multiple attack vectors secara simultan (misalnya serangan bom konvensional diikuti dengan pelepasan agen kimia atau biologi) dapat melumpuhkan kapasitas respons dan meningkatkan korban.')
    
    p2b = doc.add_paragraph()
    p2b.add_run('b.\tCyber-Physical Attacks.')
    
    p2b1 = doc.add_paragraph()
    p2b1.add_run('1)\tSerangan siber terhadap sistem kontrol fasilitas kimia, nuklir, atau infrastruktur kritis dapat menyebabkan kecelakaan atau sabotase yang menghasilkan insiden CBRNE. Stuxnet yang menargetkan program nuklir Iran menunjukkan kemungkinan ini.')
    
    p2b2 = doc.add_paragraph()
    p2b2.add_run('2)\tManipulasi sistem SCADA (Supervisory Control and Data Acquisition) di fasilitas industri dapat menyebabkan pelepasan bahan kimia berbahaya atau kecelakaan radiologi.')
    
    p2b3 = doc.add_paragraph()
    p2b3.add_run('3)\tSerangan terhadap sistem respons darurat (komunikasi, dispatch, database) dapat melumpuhkan kemampuan respons terhadap insiden CBRNE.')
    
    p2c = doc.add_paragraph()
    p2c.add_run('c.\tSupply Chain Attacks.')
    
    p2c1 = doc.add_paragraph()
    p2c1.add_run('1)\tKontaminasi produk makanan, obat-obatan, atau air minum dengan agen kimia atau biologi dapat menyebabkan korban massal dan kepanikan. Sistem keamanan supply chain perlu diperkuat.')
    
    p2c2 = doc.add_paragraph()
    p2c2.add_run('2)\tPenyelundupan material CBRNE melalui jalur perdagangan internasional merupakan ancaman serius. Sistem deteksi di pelabuhan dan perbatasan perlu ditingkatkan.')
    
    p2c3 = doc.add_paragraph()
    p2c3.add_run('3)\tInsider threat dalam supply chain (pekerja yang direkrut atau dipaksa oleh kelompok teroris) dapat memfasilitasi akses ke material berbahaya atau sabotase.')
    
    # Preparedness and Response
    p3 = doc.add_paragraph()
    p3.add_run('3.\tKesiapsiagaan dan Respons Nasional.').bold = True
    
    p3a = doc.add_paragraph()
    p3a.add_run('a.\tKerangka Hukum dan Kelembagaan.')
    
    p3a1 = doc.add_paragraph()
    p3a1.add_run('1)\tUU No. 10 Tahun 1997 tentang Ketenaganukliran mengatur penggunaan tenaga nuklir untuk tujuan damai dan keselamatan radiasi.')
    
    p3a2 = doc.add_paragraph()
    p3a2.add_run('2)\tUU No. 5 Tahun 2018 tentang Perubahan atas UU No. 15 Tahun 2003 tentang Pemberantasan Tindak Pidana Terorisme mencakup ancaman CBRNE.')
    
    p3a3 = doc.add_paragraph()
    p3a3.add_run('3)\tPeraturan Pemerintah dan regulasi teknis tentang keamanan bahan kimia berbahaya, material radioaktif, dan bahan peledak perlu terus diperbarui dan diimplementasikan secara efektif.')
    
    p3a4 = doc.add_paragraph()
    p3a4.add_run('4)\tBadan Nasional Penanggulangan Terorisme (BNPT) mengkoordinasikan upaya pencegahan dan penanggulangan terorisme termasuk ancaman CBRNE.')
    
    p3a5 = doc.add_paragraph()
    p3a5.add_run('5)\tBATEN (Badan Tenaga Nuklir Nasional) bertanggung jawab atas regulasi dan pengawasan keselamatan nuklir dan radiasi.')
    
    p3b = doc.add_paragraph()
    p3b.add_run('b.\tKapasitas Deteksi dan Pencegahan.')
    
    p3b1 = doc.add_paragraph()
    p3b1.add_run('1)\tSistem deteksi CBRNE di pelabuhan, bandara, dan perbatasan perlu diperluas dan ditingkatkan. Investasi dalam peralatan deteksi modern dan pelatihan operator diperlukan.')
    
    p3b2 = doc.add_paragraph()
    p3b2.add_run('2)\tIntelijen dan surveillance terhadap kelompok teroris, jaringan proliferasi, dan aktivitas mencurigakan terkait material CBRNE perlu diperkuat.')
    
    p3b3 = doc.add_paragraph()
    p3b3.add_run('3)\tKerja sama dengan industri dalam mengamankan fasilitas dan material berbahaya, serta melaporkan aktivitas mencurigakan, perlu ditingkatkan.')
    
    p3b4 = doc.add_paragraph()
    p3b4.add_run('4)\tProgram kesadaran publik tentang ancaman CBRNE dan cara melaporkan aktivitas mencurigakan perlu dikembangkan.')
    
    p3c = doc.add_paragraph()
    p3c.add_run('c.\tKapasitas Respons Darurat.')
    
    p3c1 = doc.add_paragraph()
    p3c1.add_run('1)\tPelatihan first responders (polisi, pemadam kebakaran, paramedis) dalam menangani insiden CBRNE perlu diperluas. Setiap kota besar perlu memiliki tim CBRNE yang terlatih dan terequip.')
    
    p3c2 = doc.add_paragraph()
    p3c2.add_run('2)\tKetersediaan peralatan proteksi diri (PPE), deteksi, dekontaminasi, dan medis untuk respons CBRNE perlu ditingkatkan dan didistribusikan secara strategis.')
    
    p3c3 = doc.add_paragraph()
    p3c3.add_run('3)\tProtokol respons darurat CBRNE yang jelas dan terlatih perlu dikembangkan dan diuji melalui latihan reguler.')
    
    p3c4 = doc.add_paragraph()
    p3c4.add_run('4)\tKapasitas rumah sakit dalam menangani korban massal CBRNE perlu diperkuat, termasuk ketersediaan antidot, dekontaminasi, dan isolasi.')
    
    p3c5 = doc.add_paragraph()
    p3c5.add_run('5)\tSistem komunikasi dan koordinasi antar lembaga dalam respons darurat CBRNE perlu diperkuat.')
    
    p3d = doc.add_paragraph()
    p3d.add_run('d.\tKerja Sama Internasional.')
    
    p3d1 = doc.add_paragraph()
    p3d1.add_run('1)\tPartisipasi aktif dalam rezim non-proliferasi internasional: NPT (Nuclear Non-Proliferation Treaty), CWC (Chemical Weapons Convention), BWC (Biological Weapons Convention).')
    
    p3d2 = doc.add_paragraph()
    p3d2.add_run('2)\tKerja sama dengan IAEA dalam nuclear security, OPCW dalam chemical weapons verification, dan WHO dalam biological threats.')
    
    p3d3 = doc.add_paragraph()
    p3d3.add_run('3)\tPertukaran informasi intelijen dengan negara sahabat tentang ancaman CBRNE, jaringan proliferasi, dan kelompok teroris.')
    
    p3d4 = doc.add_paragraph()
    p3d4.add_run('4)\tPartisipasi dalam latihan regional dan internasional untuk respons CBRNE.')
    
    p3d5 = doc.add_paragraph()
    p3d5.add_run('5)\tKerja sama dalam penelitian dan pengembangan teknologi deteksi, proteksi, dan dekontaminasi CBRNE.')
    
    # Recommendations
    p4 = doc.add_paragraph()
    p4.add_run('4.\tRekomendasi Strategis.').bold = True
    
    p4a = doc.add_paragraph()
    p4a.add_run('a.\tPenguatan Kerangka Regulasi.')
    
    p4a1 = doc.add_paragraph()
    p4a1.add_run('1)\tPerbarui dan harmonisasi regulasi tentang keamanan bahan kimia berbahaya, material radioaktif, dan bahan peledak.')
    
    p4a2 = doc.add_paragraph()
    p4a2.add_run('2)\tPerkuat enforcement dan sanksi terhadap pelanggaran regulasi keamanan CBRNE.')
    
    p4a3 = doc.add_paragraph()
    p4a3.add_run('3)\tKembangkan regulasi tentang precursor chemicals dan dual-use materials untuk mencegah penyalahgunaan.')
    
    p4b = doc.add_paragraph()
    p4b.add_run('b.\tPeningkatan Kapasitas Deteksi.')
    
    p4b1 = doc.add_paragraph()
    p4b1.add_run('1)\tInvestasi dalam sistem deteksi CBRNE di pelabuhan, bandara, perbatasan, dan lokasi strategis.')
    
    p4b2 = doc.add_paragraph()
    p4b2.add_run('2)\tPengembangan mobile detection teams yang dapat dikerahkan cepat ke lokasi insiden atau event berisiko tinggi.')
    
    p4b3 = doc.add_paragraph()
    p4b3.add_run('3)\tPelatihan intensif operator peralatan deteksi dan analis CBRNE.')
    
    p4c = doc.add_paragraph()
    p4c.add_run('c.\tPenguatan Kapasitas Respons.')
    
    p4c1 = doc.add_paragraph()
    p4c1.add_run('1)\tPembentukan dan pelatihan CBRNE response teams di setiap provinsi dengan peralatan lengkap.')
    
    p4c2 = doc.add_paragraph()
    p4c2.add_run('2)\tPengadaan dan distribusi strategis peralatan proteksi, deteksi, dekontaminasi, dan medis untuk respons CBRNE.')
    
    p4c3 = doc.add_paragraph()
    p4c3.add_run('3)\tPengembangan dan implementasi protokol respons darurat CBRNE yang terintegrasi antar lembaga.')
    
    p4c4 = doc.add_paragraph()
    p4c4.add_run('4)\tLatihan dan simulasi respons CBRNE secara reguler melibatkan semua stakeholders.')
    
    p4d = doc.add_paragraph()
    p4d.add_run('d.\tPenguatan Keamanan Fasilitas.')
    
    p4d1 = doc.add_paragraph()
    p4d1.add_run('1)\tAudit keamanan menyeluruh terhadap semua fasilitas yang menyimpan atau menggunakan material CBRNE.')
    
    p4d2 = doc.add_paragraph()
    p4d2.add_run('2)\tImplementasi physical security measures yang memadai di fasilitas berisiko tinggi.')
    
    p4d3 = doc.add_paragraph()
    p4d3.add_run('3)\tPengembangan program personnel reliability untuk pekerja yang memiliki akses ke material berbahaya.')
    
    p4d4 = doc.add_paragraph()
    p4d4.add_run('4)\tSistem accounting dan tracking yang ketat untuk semua material CBRNE.')
    
    p4e = doc.add_paragraph()
    p4e.add_run('e.\tPeningkatan Kesadaran dan Pendidikan.')
    
    p4e1 = doc.add_paragraph()
    p4e1.add_run('1)\tProgram pendidikan publik tentang ancaman CBRNE dan langkah-langkah proteksi diri.')
    
    p4e2 = doc.add_paragraph()
    p4e2.add_run('2)\tPelatihan awareness untuk industri, akademisi, dan profesional yang bekerja dengan material berbahaya.')
    
    p4e3 = doc.add_paragraph()
    p4e3.add_run('3)\tKampanye "See Something, Say Something" untuk mendorong pelaporan aktivitas mencurigakan.')
    
    p4f = doc.add_paragraph()
    p4f.add_run('f.\tPenguatan Kerja Sama.')
    
    p4f1 = doc.add_paragraph()
    p4f1.add_run('1)\tKoordinasi yang lebih baik antar lembaga pemerintah dalam pencegahan dan penanggulangan ancaman CBRNE.')
    
    p4f2 = doc.add_paragraph()
    p4f2.add_run('2)\tKemitraan dengan sektor swasta dalam mengamankan fasilitas dan supply chain.')
    
    p4f3 = doc.add_paragraph()
    p4f3.add_run('3)\tKerja sama regional dan internasional dalam pertukaran informasi, pelatihan, dan respons bersama.')
    
    # Conclusion
    p5 = doc.add_paragraph()
    p5.add_run('5.\tKesimpulan.').bold = True
    
    p5a = doc.add_paragraph()
    p5a.add_run('a.\tAncaman CBRNE merupakan salah satu ancaman keamanan nasional yang paling serius dan kompleks. Dampak potensial dari insiden CBRNE, baik yang disengaja maupun tidak disengaja, dapat devastatif terhadap kehidupan manusia, ekonomi, dan stabilitas sosial.')
    
    p5b = doc.add_paragraph()
    p5b.add_run('b.\tIndonesia menghadapi berbagai kerentanan terhadap ancaman CBRNE, termasuk keberadaan fasilitas industri kimia dan nuklir, kepadatan penduduk di kota-kota besar, posisi strategis dalam jalur perdagangan internasional, dan ancaman terorisme domestik.')
    
    p5c = doc.add_paragraph()
    p5c.add_run('c.\tKesiapsiagaan nasional dalam menghadapi ancaman CBRNE perlu terus ditingkatkan melalui penguatan regulasi, peningkatan kapasitas deteksi dan respons, pengamanan fasilitas, pendidikan publik, dan kerja sama internasional.')
    
    p5d = doc.add_paragraph()
    p5d.add_run('d.\tPendekatan whole-of-government dan whole-of-society diperlukan untuk secara efektif mencegah, mendeteksi, dan merespons ancaman CBRNE. Koordinasi antar lembaga pemerintah, kerja sama dengan sektor swasta, dan partisipasi masyarakat merupakan kunci keberhasilan.')
    
    p5e = doc.add_paragraph()
    p5e.add_run('e.\tInvestasi dalam kesiapsiagaan CBRNE bukan hanya untuk respons terhadap serangan teroris, tetapi juga untuk kecelakaan industri, bencana alam yang mempengaruhi fasilitas berbahaya, dan emerging threats di masa depan.')
    
    p5f = doc.add_paragraph()
    p5f.add_run('f.\tKesiapsiagaan CBRNE harus menjadi prioritas nasional yang berkelanjutan, dengan komitmen sumber daya yang memadai, pelatihan reguler, dan evaluasi serta perbaikan terus-menerus.')
    
    # Closing
    doc.add_paragraph()
    doc.add_paragraph()
    
    closing = doc.add_paragraph()
    closing.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = closing.add_run('--- SELESAI ---')
    run.bold = True
    
    # Save document
    output_path = '/vercel/sandbox/uploads/ANCAMAN_CBRNE_2024.docx'
    doc.save(output_path)
    print(f"Dokumen CBRNE berhasil dibuat: {output_path}")
    return output_path

if __name__ == "__main__":
    create_cbrne_document()

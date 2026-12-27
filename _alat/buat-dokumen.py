# Bangun ~/alih-aksara-cia-cia/dokumen/index.html dari halaman Dokumen Kawi
# Bahasa Cia-Cia ditulis dengan Hangeul (Unicode) dan ditampilkan dengan potongan font Noto Sans KR
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js|fitur\.js))\?v=[0-9a-f]+', r'\1', s)
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Hangeul Cia-Cia: Tulis dalam Latin, Jadi Hangeul, Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen bahasa Cia-Cia dalam Hangeul langsung di browser. Ketik huruf Latin, Hangeul muncul otomatis per blok suku kata mengikuti ejaan buku Bahasa Cia-Cia. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#eceef3" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#0f1116" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/NotoSansKR-CiaCia-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Cia-Cia';src:url('../fonts/NotoSansKR-CiaCia-Regular.woff2') format('woff2');font-weight:400 550;font-display:swap;unicode-range:U+1100-11FF,U+3130-318F,U+AC00-D7A3}\n"
    "@font-face{font-family:'Aksara Cia-Cia';src:url('../fonts/NotoSansKR-CiaCia-Bold.woff2') format('woff2');font-weight:551 900;font-display:swap;unicode-range:U+1100-11FF,U+3130-318F,U+AC00-D7A3}")
# Palet biru laut dari halaman alih aksara Cia-Cia
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#eceef3,#0f1116);--g1:light-dark(#9db6c4,#2f4a5a);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#2d5aa8,#a9c2f2);--aksen-ink:light-dark(#ffffff,#0b1730);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#f5f6f8,#0d0f13);--card:light-dark(#ffffff,#171a20);--ink:light-dark(#1a1d23,#e9ecf2);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#5d636e,#a9afba);--line:light-dark(#dfe3ea,#2b313c);--hover:light-dark(#eef1f6,#1e232c);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#1a1d23,#eef1f6);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#e9ecf1,#08090c);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#1a1d23').replace('#c98a66', '#7f9bd0').replace('#d9bba8', '#c3cfe6').replace('#f6ede6', '#eef1f6').replace('#55443a', '#454b58')
# Hangeul tidak bertumpuk ke atas dan bawah: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:1.9;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:1.9;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">찌</span><h1>Dokumen Hangeul Cia-Cia</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Kata disambung tanpa spasi"')
rep('<div class="seg seg-mati" role="group" aria-label="Spasi antarkata">', '<div class="seg seg-mati" role="group" aria-label="Spasi antarkata" style="display:none">')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan tanda" hidden></div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat">Hangeul ditulis per blok suku kata mengikuti ejaan buku Bahasa Cia-Cia. Tulis bh, dh, gh untuk ㅍ ㅌ ㅋ dan tanda petik untuk hamzah. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}\n.aks,.kertas{word-break:keep-all}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Kasuami Buton"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam Hangeul di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Hangeul ditulis per blok suku kata. p, t, k, c memakai huruf tegang: <i>tolu</i> → <span class="aks" data-aks="tolu"></span>; w memakai huruf kuno ᄫ: <i>walu</i> → <span class="aks" data-aks="walu"></span>.</li>
      <li>l di tengah kata ditulis ganda: <i>pali</i> → <span class="aks" data-aks="pali"></span>; di awal kata dengan 을: <i>lima</i> → <span class="aks" data-aks="lima"></span>. Sengau sebelum konsonan menjadi huruf akhir: <i>ompulu</i> → <span class="aks" data-aks="ompulu"></span>.</li>
      <li>Tulis bh, dh, gh untuk ㅍ, ㅌ, ㅋ, dan tanda petik untuk hamzah: <i>pa'a</i> → <span class="aks" data-aks="pa'a"></span>. Angka dan tanda baca tetap.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teks Hangeul Unicode yang bisa ditempel di mana saja. Huruf kuno ᄫ baru tersusun rapi dengan font Hangeul kuno seperti <a href="https://fonts.google.com/noto/specimen/Noto+Sans+KR">Noto Sans KR</a>; dengan font lain ᄫ bisa tampil terpisah dari vokalnya. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa, misalnya 1, 2.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraCiaCia;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // di antara blok suku kata Hangeul (blok jadi, atau huruf awal penyambung seperti ᄫ)
  const putus = t => t.replace(/(?<=[^\\s])(?=[\\uAC00-\\uD7A3\\u1100-\\u115F])/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Bahasa Cia-Cia' },
      { id: idBaru(), jenis: 'paragraf', teks: "Adi sering pali nononto televisi. Amano nopo'ombae ia nanumonto televisi kolie nomolengo." },
      { id: idBaru(), jenis: 'paragraf', teks: "Dise, rua, tolu, pa'a, lima, no'o, picu, walu, siua, ompulu." },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks Hangeul disalin. Huruf ᄫ tampil rapi dengan font Noto Sans KR.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraCiaCia;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'cia-Hang';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Cia-Cia'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'ber-Hangeul').replace('angka Kawi', 'angka biasa')
s = s.replace('Alih aksara Kawi', 'Alih aksara Cia-Cia').replace('aksara Kawi', 'Hangeul Cia-Cia').replace('Aksara Kawi', 'Hangeul Cia-Cia')
s = s.replace('/kawi/', '/cia-cia/').replace('aksara-kawi', 'aksara-cia-cia').replace('dokumen-kawi', 'dokumen-cia-cia')
s = s.replace('kaw-Kawi', 'cia-Hang').replace('kaw-Latn', 'cia-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "cia"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|Bonda|bonda|Lombongo|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
s = re.sub('\u112B(?![\u1161-\u11A7])', '\u3178', s)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
import versi
versi.pasang()

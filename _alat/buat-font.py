# Membuat subset font "Noto Sans KR" (SIL Open Font License 1.1, turunan Source Han Sans, © Adobe) untuk Hangeul Cia-Cia.
# Hanya blok suku kata yang bisa dihasilkan mesin alih aksara yang disimpan, ditambah jamo kuno ᄫ (U+112B) beserta
# vokal dan huruf akhir penyambung (U+1161–U+1175, U+11A8–U+11C2) dan fitur ljmo/vjmo/tjmo agar ᄫ tersusun menjadi blok.
# Nama keluarga font tidak diubah dan tidak memakai Reserved Font Name "Source".
# Butuh fontTools + brotli:  python3 -m pip install fonttools brotli
# Jalankan: python3 _alat/buat-font.py /jalan/ke/NotoSansKR[wght].ttf
import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
AWAL = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 15, 16, 17, 18]
VOKAL = [0, 2, 5, 7, 8, 12, 13, 17, 18, 20]
AKHIR = [0, 4, 8, 16, 21]
kode = {0xAC00 + (l * 21 + v) * 28 + t for l in AWAL for v in VOKAL for t in AKHIR}
kode |= set(range(0x3131, 0x318F))          # jamo kompatibilitas untuk tabel huruf (termasuk ㅸ U+3178)
kode |= {0x112B} | set(range(0x1100, 0x1113)) | set(range(0x1161, 0x1176)) | set(range(0x11A8, 0x11C3))
kode |= {0x20, 0xA0}
for berat, nama in [(400, 'Regular'), (700, 'Bold')]:
    f = TTFont(sys.argv[1])
    f = instancer.instantiateVariableFont(f, {'wght': berat})
    o = subset.Options()
    o.layout_features = ['ccmp', 'ljmo', 'vjmo', 'tjmo', 'locl', 'kern', 'palt']
    o.name_IDs = ['*']; o.name_languages = ['*']; o.notdef_outline = True; o.glyph_names = False
    s = subset.Subsetter(o); s.populate(unicodes=kode); s.subset(f)
    for flavor, ext in [(None, 'ttf'), ('woff2', 'woff2')]:
        f.flavor = flavor
        f.save(os.path.join(AKAR, 'fonts', f'NotoSansKR-CiaCia-{nama}.{ext}'))
    print(nama, len(f.getGlyphOrder()), 'glif')

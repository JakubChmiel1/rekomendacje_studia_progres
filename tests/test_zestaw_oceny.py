import json
import unittest
from pathlib import Path

from app.rekomendacje import policz_dopasowanie, CECHY
from app.ustawienia import PYTANIA, OBSZARY


class TestZestawuOceny(unittest.TestCase):
    def test_dwadziescia_profili_i_pytan_z_rozlacznym_podzialem(self):
        zestaw=json.loads((Path(__file__).resolve().parents[1]/'badania/zestaw_oceny.json').read_text(encoding='utf-8'))
        self.assertEqual(len(zestaw['profile']),20)
        self.assertEqual(len(zestaw['pytania']),20)
        self.assertFalse(set(zestaw['podzial']['rozwojowe']) & set(zestaw['podzial']['ocena']))
        self.assertEqual(len({p['id'] for p in zestaw['profile']}),20)
        for p in zestaw['profile']:
            self.assertEqual(set(p['ankieta']),set(PYTANIA))
            self.assertTrue(p['ankieta']['zainteresowania'])
            self.assertTrue(p['ankieta']['mocne_strony'])

    def test_punktacja_powtarzalna_dla_kazdego_profilu(self):
        zestaw=json.loads((Path(__file__).resolve().parents[1]/'badania/zestaw_oceny.json').read_text(encoding='utf-8'))
        oferty=[{'id':i,'id_kierunku':i,'nazwa':name,'uczelnia':'Uczelnia syntetyczna','obszar':code,
                 'poziom':'pierwszego stopnia','miasto':'Rzeszów','szerokosc':50.04,'dlugosc':22,
                 'tryb_studiow':'stacjonarne','jezyk':'polski','profil':'praktyczny'}
                for i,(code,name) in enumerate(OBSZARY.items(),1)]
        for p in zestaw['profile']:
            with self.subTest(profil=p['id']):
                args=(oferty,{'matura_uzupelniona':p['matura_kompletna']},p['wyniki'],p['ankieta'],p['kwalifikacje'],{})
                first=policz_dopasowanie(*args)
                second=policz_dopasowanie(*args)
                self.assertEqual([x['dopasowanie'] for x in first],[x['dopasowanie'] for x in second])
                self.assertTrue(all(0 <= x['dopasowanie'] <= 100 for x in first))


if __name__=='__main__':unittest.main()

import unittest
from scripts.import_m14_identity import refresh_new_player_ids

class ImportIdentityTests(unittest.TestCase):
    def plan(self, ident=None):
        return {'alineaciones':[{'licencia':'1234567','nombre_completo':'Jugador Prueba','jugador_id':ident}]}
    def test_player_created_by_previous_acta(self):
        plan=self.plan()
        saved=[{'id':42,'licencia':'1234567','nombre_completo':'Jugador Prueba'}]
        result=refresh_new_player_ids(plan,lambda *_:saved,str.casefold)
        self.assertEqual(result['alineaciones'][0]['jugador_id'],42)
        self.assertIsNone(plan['alineaciones'][0]['jugador_id'])
    def test_first_appearance_remains_new(self):
        self.assertIsNone(refresh_new_player_ids(self.plan(),lambda *_:[],str.casefold)['alineaciones'][0]['jugador_id'])
    def test_existing_id_is_not_overwritten(self):
        def forbidden(*args):raise AssertionError('Unexpected lookup')
        self.assertEqual(refresh_new_player_ids(self.plan(9),forbidden,str.casefold)['alineaciones'][0]['jugador_id'],9)
    def test_conflicting_name_is_rejected(self):
        with self.assertRaises(ValueError):
            refresh_new_player_ids(self.plan(),lambda *_:[{'id':42,'licencia':'1234567','nombre_completo':'Otro Jugador'}],str.casefold)
    def test_duplicate_license_is_rejected(self):
        with self.assertRaises(ValueError):
            refresh_new_player_ids(self.plan(),lambda *_:[{},{}],str.casefold)

if __name__=='__main__':unittest.main()

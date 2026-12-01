import contextlib
import io
import unittest
from scripts.extract_m14_core import simulate_events

class BenchCards(unittest.TestCase):
    def simulate(self, events):
        roster={'local':set(range(1,17)), 'visitante':set(range(1,17))}
        starting={s:set(range(1,16)) for s in roster}
        with contextlib.redirect_stdout(io.StringIO()):
            return simulate_events({'local':events,'visitante':[]},roster,starting,{'id':0})

    def test_substituted_player_yellow(self):
        e=self.simulate([(24,'Cambios',[16,15],'CT'),(29,'Expulsiones temporales',[15],'A')])
        self.assertTrue(e['participation']['local'][1])
        self.assertEqual(e['participation']['local'][0][15],24)
        self.assertEqual(e['sanction_minutes']['local'][15],5)
        self.assertEqual(e['occupancy']['local'],[15]*36)
        self.assertEqual(e['returns'],0)

    def test_unused_replacement_red(self):
        e=self.simulate([(10,'Expulsiones definitivas',[16],'A')])
        self.assertTrue(e['participation']['local'][1])
        self.assertEqual(e['occupancy']['local'],[15]*36)
        self.assertEqual(e['participation']['local'][0][16],0)

    def test_field_yellow_still_reduces_team(self):
        e=self.simulate([(10,'Expulsiones temporales',[15],'A')])
        self.assertTrue(e['participation']['local'][1])
        self.assertEqual(e['participation']['local'][0][15],31)
        self.assertEqual(e['inferior'],5)
        self.assertEqual(e['returns'],1)

    def test_bench_suspended_player_cannot_enter_early(self):
        e=self.simulate([(10,'Expulsiones temporales',[16],'A'),(12,'Cambios',[16,15],'CT')])
        self.assertFalse(e['participation']['local'][1])

    def test_bench_player_can_enter_after_penalty(self):
        e=self.simulate([(10,'Expulsiones temporales',[16],'A'),(16,'Cambios',[16,15],'CT')])
        self.assertTrue(e['participation']['local'][1])
        self.assertEqual(e['participation']['local'][0][16],20)
        self.assertEqual(e['occupancy']['local'],[15]*36)

if __name__=='__main__':
    unittest.main()

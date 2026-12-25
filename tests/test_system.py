import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from random import Random
from engine import Reading, analyze, simulate, DEVICES, SCENARIOS
from storage import save, list_events, reset

class DetectionTests(unittest.TestCase):
    def event(self, temp=65, rpm=1500, logins=0, traffic=100):
        return analyze(Reading("Motor-01",temp,rpm,logins,traffic))
    def test_normal(self): self.assertEqual(self.event()["status"],"normal")
    def test_temp_boundary(self): self.assertEqual(self.event(temp=80)["status"],"warning")
    def test_temp_critical(self): self.assertEqual(self.event(temp=100)["status"],"critical")
    def test_speed_boundary(self): self.assertEqual(self.event(rpm=3000)["status"],"normal")
    def test_overspeed(self): self.assertEqual(self.event(rpm=3001)["status"],"warning")
    def test_login_boundary(self): self.assertEqual(self.event(logins=5)["status"],"warning")
    def test_login_critical(self): self.assertEqual(self.event(logins=10)["status"],"critical")
    def test_traffic(self): self.assertEqual(self.event(traffic=800)["status"],"warning")
    def test_combined(self): self.assertEqual(len(self.event(temp=105,rpm=3500,logins=12,traffic=900)["alerts"]),4)
    def test_invalid(self):
        with self.assertRaises(ValueError): Reading("Motor-01",-1,1000,0,100)
    def test_unknown_device(self):
        with self.assertRaises(ValueError): Reading("Unknown",65,1000,0,100)
    def test_seed(self): self.assertEqual(simulate("Motor-01","Normal",Random(2)),simulate("Motor-01","Normal",Random(2)))
    def test_scenarios(self):
        for d in DEVICES:
            for s in SCENARIOS:
                result=analyze(simulate(d,s,Random(2)))
                self.assertEqual(result["status"]=="normal",s=="Normal")
    def test_storage(self):
        with TemporaryDirectory() as d:
            path=Path(d)/"test.db"
            save(self.event(),path)
            save(self.event(logins=12),path)
            rows=list_events(path=path)
            self.assertEqual(len(rows),2)
            self.assertEqual(rows[-1]["status"],"critical")
            self.assertEqual(len(list_events(limit=1,path=path)),1)
            reset(path)
            self.assertEqual(list_events(path=path),[])
if __name__=="__main__":
    unittest.main()

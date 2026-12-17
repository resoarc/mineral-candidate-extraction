import unittest,tempfile,sqlite3,contextlib,io
from pathlib import Path
from unittest.mock import patch
import extract_candidates as e
class Tests(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(e.norm("ＱＵＡＲＴＺ"),"quartz")
    def test_synthetic_extraction(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            with contextlib.closing(sqlite3.connect(root/"fixture.sqlite3")) as c, c:
                c.execute("CREATE TABLE pages(path TEXT,page INTEGER,text_sha TEXT,body TEXT,chars INTEGER,category TEXT)")
                c.execute("CREATE TABLE minerals(verified INTEGER)")
                c.execute("INSERT INTO pages VALUES(?,?,?,?,?,?)",("fixture",1,"synthetic","水晶 硬度 7",10,"test"))
            with patch.object(e,"R",root),contextlib.redirect_stdout(io.StringIO()):
                e.main()
            with contextlib.closing(sqlite3.connect(root/"fixture.sqlite3")) as c, c:
                self.assertEqual(c.execute("SELECT id,value,status FROM property_candidates").fetchone(),("quartz","7","unverified"))
                self.assertEqual(c.execute("SELECT COUNT(*) FROM extraction_state").fetchone()[0],1)


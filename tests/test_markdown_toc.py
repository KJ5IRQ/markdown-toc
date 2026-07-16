import subprocess,sys,unittest
class T(unittest.TestCase):
 def test_json_duplicate(self):
  r=subprocess.run([sys.executable,'markdown_toc.py','-','--format','json'],input='# A\n# A\n',text=True,capture_output=True)
  self.assertEqual(r.returncode,1);self.assertIn('duplicate_anchors',r.stdout)
if __name__=='__main__':unittest.main()

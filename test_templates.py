from html.parser import HTMLParser
from pathlib import Path
import unittest

class Inspect(HTMLParser):
    def __init__(self):
        super().__init__(); self.tags=[]; self.ids=set(); self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs); self.tags.append(tag)
        if 'id' in a: self.ids.add(a['id'])
        if tag in ('a','link') and 'href' in a: self.links.append(a['href'])

class Templates(unittest.TestCase):
    def test_documents(self):
        for folder in ('fieldnotes','service-desk'):
            with self.subTest(folder=folder):
                root=Path(__file__).parent/'templates'/folder
                raw=(root/'index.html').read_text(encoding='utf-8')
                p=Inspect(); p.feed(raw)
                for tag in ('html','title','header','nav','main','footer','h1'):
                    self.assertIn(tag,p.tags)
                self.assertEqual(p.tags.count('h1'),1)
                self.assertIn('viewport',raw)
                for href in p.links:
                    if href.startswith('#'): self.assertIn(href[1:],p.ids)
                    elif ':' not in href: self.assertTrue((root/href).is_file())

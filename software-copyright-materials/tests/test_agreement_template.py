"""Ensure the public reusable agreement contains no signatures or identity records."""
from pathlib import Path
import re
import unittest
from zipfile import ZipFile
import xml.etree.ElementTree as ET

ASSETS=Path(__file__).resolve().parents[1]/'assets'
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}


class AgreementTemplateTests(unittest.TestCase):
    def test_docx_has_placeholders_and_no_embedded_signatures(self):
        with ZipFile(ASSETS/'cooperative-development-agreement.docx') as archive:
            self.assertIsNone(archive.testzip())
            self.assertFalse(any(n.startswith(('word/media/','customXml/')) for n in archive.namelist()))
            doc=ET.fromstring(archive.read('word/document.xml'))
            text=''.join(doc.itertext())
            self.assertIn('{{软件全称}}',text)
            for role in '甲乙丙丁':
                self.assertIn('{{'+role+'方姓名}}',text)
                self.assertIn('{{'+role+'方证件号码}}',text)
            self.assertFalse(re.search(r'(?<!\d)\d{17}[\dXx](?!\d)',text))
            self.assertEqual(len(doc.findall('.//w:drawing',NS)),0)
            self.assertNotIn('docProps/custom.xml',archive.namelist())

    def test_markdown_contains_matching_placeholders(self):
        text=(ASSETS/'cooperative-development-agreement.md').read_text(encoding='utf-8')
        for field in ('软件全称','版本号','合作期限','开发完成日期'):
            self.assertIn('{{'+field+'}}',text)
        self.assertFalse(re.search(r'(?<!\d)\d{17}[\dXx](?!\d)',text))


if __name__=='__main__':
    unittest.main()

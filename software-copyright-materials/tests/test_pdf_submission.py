"""Synthetic PDF fixtures test submission page counts and order; no project materials used."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT=Path(__file__).resolve().parents[1]/'scripts/finalize_submission_pdfs.py'


@unittest.skipUnless(importlib.util.find_spec('pypdf'),'pypdf is required for PDF tests')
class PdfSubmissionTests(unittest.TestCase):
    def setUp(self):
        self.temporary=tempfile.TemporaryDirectory(prefix='copyright-pdf-test-')
        self.root=Path(self.temporary.name)
        spec=importlib.util.spec_from_file_location('pdf_submission_test_target',SCRIPT)
        self.module=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.module)

    def tearDown(self):
        self.temporary.cleanup()

    def pdf(self,name,pages,width=500,encrypted=False):
        from pypdf import PdfWriter
        writer=PdfWriter()
        for _ in range(pages):writer.add_blank_page(width=width,height=800)
        if encrypted:writer.encrypt('synthetic-test-password')
        path=self.root/name
        with path.open('wb') as stream:writer.write(stream)
        writer.close()
        return path

    def run_cli(self,*options,out=None):
        arguments=[str(SCRIPT),'--software-name','示例软件','--out-dir',str(out or self.root/'out'),*map(str,options)]
        from unittest.mock import patch
        with patch.object(sys,'argv',arguments),contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
            self.module.main()

    def test_merges_exactly_sixty_pages_in_front_then_back_order(self):
        from pypdf import PdfReader
        front=self.pdf('front.pdf',30,500);back=self.pdf('back.pdf',30,600)
        manual=self.pdf('manual.pdf',2);agreement=self.pdf('agreement.pdf',3)
        self.run_cli('--front',front,'--back',back,'--manual',manual,'--agreement',agreement)
        result=PdfReader(self.root/'out/示例软件_代码鉴别材料.pdf')
        self.assertEqual(len(result.pages),60)
        self.assertEqual([int(p.mediabox.width) for p in result.pages],[500]*30+[600]*30)
        self.assertEqual(len(list((self.root/'out').glob('*代码*.pdf'))),1)
        manifest=json.loads((self.root/'out/PDF生成清单.json').read_text(encoding='utf-8'))
        self.assertEqual([o['pages'] for o in manifest['outputs']],[60,2,3])

    def test_rejects_short_front_segment_before_writing_outputs(self):
        with self.assertRaises(SystemExit):
            self.run_cli('--front',self.pdf('front.pdf',29),'--back',self.pdf('back.pdf',30),'--manual',self.pdf('manual.pdf',1))
        self.assertFalse((self.root/'out').exists())

    def test_whole_program_uses_real_page_count_under_sixty(self):
        self.run_cli('--all-code',self.pdf('whole.pdf',12),'--manual',self.pdf('manual.pdf',1))
        from pypdf import PdfReader
        self.assertEqual(len(PdfReader(self.root/'out/示例软件_代码鉴别材料.pdf').pages),12)

    def test_whole_program_cannot_bypass_sixty_page_split(self):
        with self.assertRaises(SystemExit):
            self.run_cli('--all-code',self.pdf('whole.pdf',60),'--manual',self.pdf('manual.pdf',1))

    def test_prevents_overwriting_manual_before_any_output_is_written(self):
        manual=self.pdf('示例软件_操作手册.pdf',1)
        with self.assertRaises(SystemExit):
            self.run_cli('--front',self.pdf('front.pdf',30),'--back',self.pdf('back.pdf',30),'--manual',manual,out=self.root)
        self.assertFalse((self.root/'示例软件_代码鉴别材料.pdf').exists())

    def test_rejects_encrypted_input(self):
        with self.assertRaises(SystemExit):
            self.run_cli('--all-code',self.pdf('whole.pdf',12,encrypted=True),'--manual',self.pdf('manual.pdf',1))


if __name__=='__main__':
    unittest.main()

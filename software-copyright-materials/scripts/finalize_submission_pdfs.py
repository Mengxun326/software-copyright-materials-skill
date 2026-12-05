#!/usr/bin/env python3
"""Package exported PDFs; join code halves without altering page content or adding pages."""
from __future__ import annotations
import argparse
import hashlib
import json
from io import BytesIO
from pathlib import Path
import shutil


def main():
    from pypdf import PdfReader, PdfWriter
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--software-name',required=True)
    parser.add_argument('--out-dir',required=True)
    parser.add_argument('--front',help='Exported first 30 pages PDF')
    parser.add_argument('--back',help='Exported last 30 pages PDF')
    parser.add_argument('--all-code',help='Entire program PDF, only when fewer than 60 pages')
    parser.add_argument('--manual',required=True,help='Exported operation manual PDF')
    parser.add_argument('--agreement',help='Exported cooperative development agreement PDF')
    args=parser.parse_args()
    if not args.software_name.strip() or args.software_name.strip() in ('.','..') or any(c in args.software_name for c in '\\/:*?"<>|'):
        parser.error('Software name contains unsupported filename characters')
    if args.all_code:
        if args.front or args.back:parser.error('--all-code cannot be combined with --front/--back')
        inputs=[Path(args.all_code)]
    else:
        if not args.front or not args.back:parser.error('Provide both --front and --back, or --all-code')
        inputs=[Path(args.front),Path(args.back)]
    inputs += [Path(args.manual)] + ([Path(args.agreement)] if args.agreement else [])
    readers={}
    for path in inputs:
        if not path.is_file():parser.error(f'Input does not exist: {path}')
        reader=PdfReader(BytesIO(path.read_bytes()))
        if reader.is_encrypted or not reader.pages:parser.error(f'Input is encrypted or empty: {path}')
        readers[path]=reader
    if args.all_code:
        if len(readers[Path(args.all_code)].pages)>=60:parser.error('Whole-program mode requires fewer than 60 PDF pages')
    else:
        for path in (Path(args.front),Path(args.back)):
            if len(readers[path].pages)!=30:
                parser.error(f'{path.name} has {len(readers[path].pages)} pages; expected exactly 30. Fix export pagination first.')
    out=Path(args.out_dir)
    input_paths={p.resolve() for p in inputs}
    planned=[out/f'{args.software_name}_代码鉴别材料.pdf',out/f'{args.software_name}_操作手册.pdf']
    if args.agreement:planned.append(out/f'{args.software_name}_合作开发协议.pdf')
    if any(p.resolve() in input_paths for p in planned):parser.error('Output must not overwrite an input')
    out.mkdir(parents=True,exist_ok=True)
    outputs=[]
    code_target=out/f'{args.software_name}_代码鉴别材料.pdf'
    if code_target.resolve() in {p.resolve() for p in inputs}:parser.error('Output must not overwrite an input')
    writer=PdfWriter()
    source_code=inputs[:1 if args.all_code else 2]
    for path in source_code:
        for page in readers[path].pages:writer.add_page(page)
    if not args.all_code:
        writer.add_outline_item('代码前30页',0)
        writer.add_outline_item('代码后30页',30)
    writer.add_metadata({'/Title':args.software_name+' 代码鉴别材料'})
    with code_target.open('wb') as stream:writer.write(stream)
    merged=PdfReader(BytesIO(code_target.read_bytes()))
    expected=sum(len(readers[p].pages) for p in source_code)
    assert len(merged.pages)==expected
    index=0
    for path in source_code:
        for page in readers[path].pages:
            assert page.extract_text()==merged.pages[index].extract_text(),f'Page content changed at page {index+1}'
            index+=1
    outputs.append({'file':code_target.name,'pages':expected,'source_page_order':'front30_then_back30' if not args.all_code else 'whole_program','text_preservation_verified':True})
    for source,label in [(args.manual,'操作手册'),(args.agreement,'合作开发协议')]:
        if source:
            target=out/f'{args.software_name}_{label}.pdf'
            if target.resolve() in {p.resolve() for p in inputs}:parser.error('Output must not overwrite an input')
            shutil.copyfile(source,target)
            outputs.append({'file':target.name,'pages':len(PdfReader(target).pages)})
    for item in outputs:
        item['sha256']=hashlib.sha256((out/item['file']).read_bytes()).hexdigest()
    report={'software_name':args.software_name,'submission_format':'PDF','outputs':outputs,'code_pdf_count':1,'editable_sources_are_not_submission_files':True,'visual_review_required':True}
    (out/'PDF生成清单.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()

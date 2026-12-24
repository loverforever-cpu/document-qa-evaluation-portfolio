import sys,json,zipfile,hashlib,collections,re
from decimal import Decimal, ROUND_HALF_UP
def H(b):return hashlib.sha256(b).hexdigest()
def validate(f):
    manifest={}
    for l in f['SHA256SUMS.txt'].decode('utf8').splitlines():
        h,n=l.split('  ',1);assert re.fullmatch('[a-f0-9]{64}',h) and n not in manifest
        manifest[n]=h
    assert set(manifest)==set(f)-{'SHA256SUMS.txt'} and all(H(f[n])==h for n,h in manifest.items())
    s=json.loads(f['source/source_manifest.json']);d=json.loads(f['gold/dataset.json']);q=json.loads(f['questions/questions.json'])
    c=json.loads(f['gold/challenge_examples.json']);o=json.loads(f['questions/owner_responses_template.json'])
    pages=[1,2,3,4,5,6,7,18]
    assert s['release_number']=='USDL-24-2477' and s['release_date']=='2024-12-06' and s['original_pdf_physical_page_count']==39
    assert s['allowed_original_pdf_physical_pages']==d['allowed_original_pdf_physical_pages']==q['allowed_original_pdf_physical_pages']==pages
    if s['original_pdf_bundled']:assert H(f['source/empsit_12062024.pdf'])==s['original_pdf_sha256']
    else:assert 'source/empsit_12062024.pdf' not in f and s['original_pdf_sha256'] is None
    items=d['items'];ids=['RQ%03d'%i for i in range(1,8)];counts=collections.Counter(x['category'] for x in items)
    assert counts==dict.fromkeys(['summarization','location','comparison','fact_based','multi_hop','reasoning','contextual'],1)
    assert d['record_count']==q['record_count']==len(items)==7 and len({x['question'] for x in items})==7 and [x['id'] for x in items]==ids
    assert set(q)=={'dataset_name','record_count','allowed_original_pdf_physical_pages','items'}
    assert q['items']==[{'id':x['id'],'question':x['question']} for x in items]
    assert [x['id'] for x in o['items']]==ids and all(v is None for x in o['items'] for k,v in x.items() if k!='id')
    assert all(v is None for v in o['actual_owner_minutes'].values())
    md=f['questions/QUESTIONS.md'].decode('utf8')
    assert re.findall(r'(?m)^### (RQ\d{3})\n([^\n]+)\n\nResponse: _+\n\nSupporting source location\(s\): _+$',md)==[(x['id'],x['question']) for x in items]
    assert md.count('Response: ')==md.count('Supporting source location(s): ')==7
    all_e=set();npoints=0;ncells=0
    for x in items:
        assert x['answerability']=='answerable_within_scope' and x['owner_review_status']=='pending'
        assert x['reference_answer'].strip() and x['reference_answer'] not in md and x['rationale'].strip()
        local=set()
        for e in x['evidence']:
            eid=e['evidence_id'];pg=e['original_physical_page']
            assert eid not in all_e and eid.startswith(x['id']+'-') and pg in pages and e['document_id']==s['document_id']
            assert e['page_url']==s['original_pdf_url']+'#page='+str(pg)
            assert e['area'].strip() and e['locator'].strip() and e['observation'].strip()
            for cell in e.get('cells',[]):
                assert set(cell)=={'row','column','value','unit'} and isinstance(cell['value'],(int,float)) and cell['row'] and cell['column'] and cell['unit']
                ncells+=1
            all_e.add(eid);local.add(eid)
        r=x['rubric'];required=set(r['required_evidence_ids']);supp=set(r['supplementary_evidence_ids']);used=set();pids=set()
        assert required and not(required&supp) and required|supp==local and r['acceptable_variants'] and r['reject_examples']
        for p in r['required_points']:
            pid=p['point_id'];assert pid not in pids and pid.startswith(x['id']+'-')
            pids.add(pid);sp=set(p['supporting_evidence_ids']);assert sp and sp<=local and p['description'].strip()
            used|=sp;npoints+=1
        assert required==used
    assert c['included_in_main_dataset'] is False and c['record_count']==len(c['cases'])==4 and len({x['id'] for x in c['cases']})==4
    for x in c['cases']:
        assert x['base_question_id'] in ids and x['status']=='not_run' and x['observed_output'] is None
        if x['kind']=='evidence_ablation':assert set(x['withheld_original_pages'])==set(pages)-set(x['available_original_pages'])
        else:assert x['kind']=='negative_candidate' and x['candidate_answer']
    # Independent arithmetic on expected transcribed values; verify the stored gold depends on the same table cells.
    by={x['id']:x for x in items}
    cmp=by['RQ003']['evidence'];u=[x['value'] for x in cmp[0]['cells']];r=[Decimal(str(x['value'])) for x in cmp[1]['cells']]
    assert u==[6984,7145,161] and u[1]-u[0]==u[2] and r[1]-r[0]==r[2]==Decimal('0.1')
    multi=by['RQ005']['evidence'];a=[x['value'] for x in multi[0]['cells']];b=multi[1]['cells'][0]['value']
    assert a==[161496,161141,-355] and a[1]-a[0]==a[2] and abs(a[2])*1000<600000 and b==227 and b*1000>130000
    rat=by['RQ006']['evidence'];n=rat[0]['cells'][0]['value'];den=rat[1]['cells'][0]['value']
    assert (n,den)==(1661,7145) and (Decimal(n)/Decimal(den)*100).quantize(Decimal('0.1'),rounding=ROUND_HALF_UP)==Decimal('23.2')
    return {'files':len(f),'hashes_verified':len(manifest),'primary_questions':7,'categories':dict(sorted(counts.items())),'evidence_locators':len(all_e),'table_cells':ncells,'rubric_points':npoints,'arithmetic_checks':'PASS','scope_and_link_checks':'PASS','question_only_json':'PASS','question_only_markdown':'PASS','blank_owner_template':'PASS','challenge_cases':4,'challenge_cases_executed':0,'original_pdf_bundled':s['original_pdf_bundled'],'human_review':'PENDING'}
def check_zip(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
        return validate({n:z.read(n) for n in z.namelist()})
if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('Usage: python validate.py ARCHIVE.zip')
    print(json.dumps(check_zip(sys.argv[1]),indent=2))

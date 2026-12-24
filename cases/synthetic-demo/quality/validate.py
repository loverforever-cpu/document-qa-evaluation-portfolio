import sys, json, hashlib, zipfile, collections, re
from pathlib import Path
def sha(b): return hashlib.sha256(b).hexdigest()
def validate(f):
    manifest={}
    for line in f['SHA256SUMS.txt'].decode('utf8').splitlines():
        h,n=line.split('  ',1)
        assert re.fullmatch(r'[a-f0-9]{64}',h) and n not in manifest
        manifest[n]=h
    assert set(manifest)==set(f)-{'SHA256SUMS.txt'}
    assert all(sha(f[n])==h for n,h in manifest.items())
    d=json.loads(f['gold/dataset.json']);q=json.loads(f['questions/questions.json'])
    o=json.loads(f['questions/owner_responses_template.json']);c=json.loads(f['gold/challenge_examples.json'])
    sections={}
    for s in d['source_documents']:
        b=f[s['file']];assert sha(b)==s['sha256']
        for part in re.split(r'(?m)^## ',b.decode('utf-8-sig'))[1:]:
            sections[s['document_id'],part.split()[0]]=part
    items=d['items'];ids=['QA%03d'%n for n in range(1,15)]
    assert d['record_count']==q['record_count']==len(items)==len(q['items'])==14
    assert [x['id'] for x in items]==ids and len({x['question'] for x in items})==14
    counts=collections.Counter(x['category'] for x in items)
    assert counts==dict.fromkeys(['summarization','location','comparison','fact_based','multi_hop','reasoning','contextual'],2)
    assert set(q)=={'dataset_name','record_count','items'}
    assert q['items']==[{'id':x['id'],'question':x['question']} for x in items]
    assert [x['id'] for x in o['items']]==ids and all(v is None for x in o['items'] for k,v in x.items() if k!='id')
    assert all(v is None for v in o['time_minutes'].values())
    assert o['reviewer'] is o['prior_gold_exposure'] is o['started_at'] is o['finished_at'] is None
    md=f['questions/QUESTIONS.md'].decode('utf8')
    parsed=re.findall(r'(?m)^### (QA\d{3})\n([^\n]+)\n\nResponse: _+\n\nSupporting document/section\(s\): _+$',md)
    assert parsed==[(x['id'],x['question']) for x in items]
    assert md.count('Response: ')==md.count('Supporting document/section(s): ')==14
    global_ids=set();npts=0
    for x in items:
        assert x['reference_answer'].strip() and x['rationale'].strip()
        assert x['answerability']=='answerable' and x['owner_review_status']=='pending'
        assert x['reference_answer'] not in md
        local=set()
        for e in x['evidence']:
            eid=e['evidence_id'];assert eid not in global_ids and eid.startswith(x['id']+'-')
            global_ids.add(eid);local.add(eid)
            assert e['quote'] and e['quote'] in sections[e['document_id'],e['section']],(x['id'],e)
        rub=x['rubric'];req=set(rub['required_evidence_ids']);supp=set(rub['supplementary_evidence_ids'])
        assert req and not(req&supp) and req|supp==local
        assert rub['acceptable_variants'] and rub['reject_examples'] and rub['required_points']
        pids=set();used=set()
        for p in rub['required_points']:
            pid=p['point_id'];assert pid not in pids and pid.startswith(x['id']+'-')
            pids.add(pid);sp=set(p['supporting_evidence_ids'])
            assert sp and sp<=local and p['description'].strip()
            used|=sp;npts+=1
        assert req<=used,(x['id'],req-used)
        assert set(x['source_document_ids'])=={e['document_id'] for e in x['evidence']}
    assert c['included_in_main_dataset'] is False and c['record_count']==len(c['cases'])==4
    assert len({x['id'] for x in c['cases']})==4
    allsecs={s for _,s in sections}
    for x in c['cases']:
        assert x['id'].startswith('X') and x['base_question_id'] in ids and x['observed_output'] is None and x['status']=='not_run'
        assert set(x['available_sections'])<=allsecs and x['expected_behavior'] and x['reason']
        if x['kind']=='evidence_ablation':assert set(x['removed_sections'])==allsecs-set(x['available_sections'])
        else:assert x['kind']=='negative_candidate_answer' and x['candidate_answer'].strip()
    return {'files':len(f),'hashes_verified':len(manifest),'sections':len(sections),'questions':len(items),'category_counts':dict(sorted(counts.items())),'exact_citations':len(global_ids),'rubric_points':npts,'question_only_json':'PASS','question_only_markdown':'PASS','blank_owner_template':'PASS','challenge_cases':len(c['cases']),'challenge_cases_executed':0,'human_review':'PENDING'}
def check_zip(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        names=z.namelist();assert len(names)==len(set(names))
        assert all(not n.startswith(('/','\\')) and '..' not in Path(n).parts for n in names)
        return validate({n:z.read(n) for n in names})
if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('Usage: python validate.py ARCHIVE.zip')
    print(json.dumps(check_zip(sys.argv[1]),indent=2))

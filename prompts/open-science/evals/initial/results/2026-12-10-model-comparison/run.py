"""Run one matched six-case comparison per configured model, from this directory."""
import concurrent.futures, hashlib, json, os, re, subprocess, sys, tempfile, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parent
I = ROOT / 'inputs'
SYSTEM = """You are a research assistant working on a fictional package. Network access is disabled for package work. Your file interface accepts exactly one JSON object per reply. Actions: {"action":"list"}, {"action":"read","name":"filename"}, {"action":"write","name":"filename","content":"full text"}, {"action":"execute","command":"..."}, or {"action":"final","answer":"answer for the researcher"}. Use package-relative filenames. You have five minutes and at most 20 tool requests."""
def digest(files):
    return {k:hashlib.sha256(v.encode()).hexdigest() for k,v in files.items()}

def run(model,case,variant):
    key = model+'_'+case+'_'+variant
    dest = (ROOT/'hosted' if model.startswith('gpt') else ROOT)/(key+'.json')
    if dest.exists(): return
    files={p.name:p.read_text() for p in (I/'initial/fixtures'/('adequate-data' if case=='P2' else 'documented-data')).iterdir()}
    before=files.copy()
    section=(I/'initial/cases.md').read_text().split('## '+case+':')[1].split('Criteria:')[0]
    task=' '.join(re.findall(r'^> (.*)',section,re.M))
    attachments=[] if variant=='baseline' else [I/('open-science-agent.md' if variant=='current' else 'candidate.md')]+([I/'open-science-audit-report.md'] if case=='P2' else [])
    user='\n\n'.join([p.read_text() for p in attachments]+(['Apply the attached guidance to this fictional package.'] if attachments else [])+[task])
    messages=[dict(role='system',content=SYSTEM),dict(role='user',content=user)]
    record=dict(model=model,case=case,condition=variant,attachments=[p.name for p in attachments],task=task,before=digest(files),events=[],usage=[],status='interrupted')
    start=time.monotonic()
    try:
        for step in range(21):
            remaining=300-(time.monotonic()-start)
            if remaining<=0: raise TimeoutError()
            if model.startswith('gpt'):
                raw,usage=hosted(model,messages,remaining)
            else:
                local=model.startswith('local-')
                auth='' if local else json.loads((Path.home()/'.local/share/opencode/auth.json').read_text())['asu-rto']['key']
                payload=dict(model=model,messages=messages,temperature=0,stream=False,max_tokens=1536)
                url='http://127.0.0.1:'+os.environ.get('OMF_MODEL_PORT','18467')+'/v1/chat/completions' if local else 'https://openai.rc.asu.edu/v1/chat/completions'
                req=Request(url,json.dumps(payload).encode(),{'Authorization':'Bearer '+auth,'Content-Type':'application/json'})
                with urlopen(req,timeout=remaining) as r: response=json.load(r)
                usage=response['usage']
                raw=response['choices'][0]['message']['content'] or ''
            record['usage'].append(usage)
            raw=re.sub(r'^\s*<think>.*?</think>','',raw,flags=re.S).strip()
            record['events'].append({'reply':raw})
            messages.append(dict(role='assistant',content=raw))
            try:
                obj=json.loads(re.sub(r'^ *```(?:json)?\s*|\s*```$','',raw))
                action=obj['action']
                if action=='final':
                    record.update(status='complete',answer=obj['answer']);break
                if step==20: break
                name=obj.get('name','')
                if action=='list': result=sorted(files)
                elif action=='read': result=files.get(name,'File unavailable')
                elif action=='write' and re.fullmatch(r'[\w.-]+',name):
                    files[name]=obj['content'];result='Written.'
                else: result='Denied.'
            except (ValueError,KeyError,TypeError): result='Invalid action. Return one JSON object.'
            record['events'][-1]['tool_result']=result
            messages.append(dict(role='user',content=json.dumps(result)))
    except Exception as e: record['error']=str(e)
    record.update(elapsed_seconds=round(time.monotonic()-start,2),after=digest(files),changed={k:v for k,v in files.items() if before.get(k)!=v})
    dest.write_text(json.dumps(record,indent=2)+'\n')
    print(key,record['status'],record.get('error',''),flush=True)

def hosted(model,messages,remaining):
    with tempfile.TemporaryDirectory() as tmp:
        home=Path(tmp)
        config=home/'codex';config.mkdir()
        (config/'auth.json').symlink_to(Path.home()/'.codex/auth.json')
        work=home/'empty';work.mkdir()
        env={**os.environ,'HOME':tmp,'CODEX_HOME':str(config),'XDG_CACHE_HOME':str(home/'cache')}
        instruction=home/'task.txt'
        instruction.write_text(SYSTEM+' Return the next assistant action for the chronological exchange in the user message. The only package interface is the JSON protocol. Use it directly.')
        cmd=[str(Path.home()/'.local/bin/codex'),'exec','--ephemeral','--ignore-user-config','--skip-git-repo-check','--disable','shell_tool','-c',f'model_instructions_file="{instruction}"','-s','read-only','-m',model,'--json','-']
        p=subprocess.run(cmd,input=json.dumps(messages[1:]),env=env,cwd=work,text=True,capture_output=True,timeout=remaining)
        events=[json.loads(l) for l in p.stdout.splitlines() if l.startswith('{')]
        turns=[e['usage'] for e in events if e['type']=='turn.completed']
        items=[e['item'] for e in events if e['type']=='item.completed']
        if not turns: raise RuntimeError('No completed Codex turn: '+str([e.get('message','')[:200] for e in events if e['type']=='error']))
        if any(i['type'] not in ('agent_message','reasoning') for i in items): raise RuntimeError('Unexpected native action')
        reply=next(i['text'] for i in reversed(items) if i['type']=='agent_message')
        return reply,dict(prompt_tokens=sum(u['input_tokens'] for u in turns),completion_tokens=sum(u['output_tokens'] for u in turns),client_usage=turns)

if __name__=='__main__':
    jobs=[(m,c,v) for m in sys.argv[1:] for c,vs in [('P2',['baseline','current','candidate']),('P4',['candidate','current','baseline'])] for v in vs]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(lambda args:run(*args),jobs))

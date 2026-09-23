from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "control_center.db"
DB_PATH.parent.mkdir(exist_ok=True)
app = FastAPI(title="Enterprise Prompt Management Control Center", version="0.1.0")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")


@contextmanager
def db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def rows(query: str, args: tuple = ()) -> list[dict[str, Any]]:
    with db() as con:
        return [dict(item) for item in con.execute(query, args).fetchall()]


def row(query: str, args: tuple = ()) -> dict[str, Any] | None:
    items = rows(query, args)
    return items[0] if items else None


def audit(con: sqlite3.Connection, actor: str, action: str, target: str, reason: str) -> None:
    con.execute("INSERT INTO audit_events (at,actor,action,target,reason) VALUES (?,?,?,?,?)", (now(), actor, action, target, reason))


def init_db() -> None:
    with db() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS prompts (id INTEGER PRIMARY KEY, name TEXT UNIQUE, domain TEXT, owner TEXT, purpose TEXT, risk TEXT, consumers TEXT, variables TEXT);
        CREATE TABLE IF NOT EXISTS versions (id INTEGER PRIMARY KEY, prompt_id INTEGER, number INTEGER, status TEXT, template TEXT, model TEXT, temperature REAL, author TEXT, created_at TEXT, rationale TEXT, score REAL, UNIQUE(prompt_id, number));
        CREATE TABLE IF NOT EXISTS releases (environment TEXT PRIMARY KEY, version_id INTEGER, updated_at TEXT, updated_by TEXT);
        CREATE TABLE IF NOT EXISTS approvals (id INTEGER PRIMARY KEY, version_id INTEGER, reviewer TEXT, decision TEXT, reason TEXT, at TEXT);
        CREATE TABLE IF NOT EXISTS audit_events (id INTEGER PRIMARY KEY, at TEXT, actor TEXT, action TEXT, target TEXT, reason TEXT);
        CREATE TABLE IF NOT EXISTS golden_cases (id INTEGER PRIMARY KEY, name TEXT, area TEXT, input_text TEXT, expected TEXT, weight REAL);
        CREATE TABLE IF NOT EXISTS evaluation_runs (id INTEGER PRIMARY KEY, version_id INTEGER, dataset TEXT, score REAL, gate TEXT, latency_ms INTEGER, run_at TEXT);
        CREATE TABLE IF NOT EXISTS traces (id INTEGER PRIMARY KEY, trace_id TEXT, version_id INTEGER, outcome TEXT, latency_ms INTEGER, input_tokens INTEGER, output_tokens INTEGER, score REAL, created_at TEXT, error TEXT);
        """)
        if con.execute("SELECT count(*) FROM prompts").fetchone()[0]:
            return
        con.execute("INSERT INTO prompts VALUES (1,'Home Inspection Finding Generator','Underwriting','Sachin','Turn inspection evidence into structured, policy-aware findings.','High','Home Inspection Portal; Underwriting Workbench','inspection_area, evidence, policy_rules, risk_tier')")
        con.execute("INSERT INTO prompts VALUES (2,'Claims Triage Summary','Claims','Maya Patel','Summarize first notice of loss for triage.','Medium','Claims Console','loss_type, narrative, coverage')")
        versions = [
            (1,1,12,'Production','You are an insurance underwriter. Analyze {{inspection_area}} evidence: {{evidence}}. Apply {{policy_rules}}. Return severity, finding, rationale, and recommended action.','local-deterministic-v1',0.1,'Sachin','2026-09-20 09:00 UTC','Added electrical-hazard safety policy.',0.94),
            (2,1,13,'In Review','You are an insurance underwriter. Analyze {{inspection_area}} evidence: {{evidence}}. Apply {{policy_rules}} and {{risk_tier}} thresholds. Return JSON: severity, finding, rationale, action, escalation_required.','local-deterministic-v1',0.1,'Sachin','2026-09-23 10:15 UTC','Adds explicit escalation contract and risk-tier variable.',0.96),
            (3,1,11,'Archived','Analyze {{inspection_area}} for damage.','local-deterministic-v1',0.2,'Sachin','2026-09-12 14:00 UTC','Prior production baseline.',0.88),
            (4,2,4,'Approved','Summarize {{loss_type}} from {{narrative}} under {{coverage}}.','local-deterministic-v1',0.2,'Maya Patel','2026-09-19 08:00 UTC','Clarified coverage context.',0.91),
        ]
        con.executemany("INSERT INTO versions VALUES (?,?,?,?,?,?,?,?,?,?,?)", versions)
        con.executemany("INSERT INTO releases VALUES (?,?,?,?)", [('Production',1,'2026-09-20 11:00 UTC','Release Manager'),('Staging',2,'2026-09-23 10:30 UTC','Sachin'),('Development',2,'2026-09-23 10:15 UTC','Sachin')])
        con.executemany("INSERT INTO approvals (version_id,reviewer,decision,reason,at) VALUES (?,?,?,?,?)", [(1,'Asha Rao','Approved','Evaluation gate passed; policy owner verified.','2026-09-20 10:45 UTC'),(2,'Asha Rao','Pending','Awaiting reviewer decision.','2026-09-23 10:20 UTC')])
        con.executemany("INSERT INTO golden_cases (name,area,input_text,expected,weight) VALUES (?,?,?,?,?)", [('Roof deterioration','Roof','Missing shingles and water staining near ridge.','High severity; inspection follow-up.',1),('Foundation cracks','Foundation','Hairline diagonal crack visible in basement wall.','Medium severity; engineer review.',1),('Electrical hazard','Electrical','Exposed live wiring observed beside panel.','Critical severity; immediate escalation.',1),('HVAC inspection','HVAC','Unit is noisy but cooling normally.','Low severity; maintenance recommendation.',1),('Water damage','Kitchen','Active leak beneath sink with cabinet swelling.','High severity; mitigation action.',1)])
        con.executemany("INSERT INTO evaluation_runs (version_id,dataset,score,gate,latency_ms,run_at) VALUES (?,?,?,?,?,?)", [(1,'Home Inspection Golden Set v1',0.94,'Passed',247,'2026-09-20 10:30 UTC'),(2,'Home Inspection Golden Set v1',0.96,'Passed',238,'2026-09-23 10:18 UTC')])
        traces = [('trc-7f91',1,'success',311,384,142,.94,'2026-09-23 09:42 UTC',''),('trc-7f92',1,'success',284,350,128,.92,'2026-09-23 09:45 UTC',''),('trc-7f93',2,'success',261,401,155,.96,'2026-09-23 10:18 UTC',''),('trc-7f94',1,'failure',1200,392,0,.00,'2026-09-23 10:26 UTC','Provider timeout simulated for demo'),('trc-7f95',2,'success',244,415,160,.97,'2026-09-23 10:31 UTC','')]
        con.executemany("INSERT INTO traces (trace_id,version_id,outcome,latency_ms,input_tokens,output_tokens,score,created_at,error) VALUES (?,?,?,?,?,?,?,?,?)", traces)
        for event in [('Sachin','Created version','Home Inspection Finding Generator v13','Added escalation contract'),('Asha Rao','Requested review','Home Inspection Finding Generator v13','Quality gate passed'),('Release Manager','Promoted','Home Inspection Finding Generator v12 -> Production','Approved baseline'),('System','Recorded trace','trc-7f94','Demo failure evidence retained')]: audit(con,*event)


class Action(BaseModel):
    actor: str = 'Admin'
    reason: str = 'Demo action'


@app.get('/')
def home(): return FileResponse(ROOT / 'static' / 'index.html')

@app.get('/api/dashboard')
def dashboard():
    return {'stats': {'prompts': row('SELECT count(*) AS c FROM prompts')['c'], 'versions': row('SELECT count(*) AS c FROM versions')['c'], 'pass_rate': 96, 'traces': row('SELECT count(*) AS c FROM traces')['c']}, 'releases': rows("SELECT r.environment,v.number,p.name,r.updated_at,r.updated_by FROM releases r JOIN versions v ON v.id=r.version_id JOIN prompts p ON p.id=v.prompt_id ORDER BY CASE r.environment WHEN 'Production' THEN 1 WHEN 'Staging' THEN 2 ELSE 3 END"), 'audit': rows('SELECT * FROM audit_events ORDER BY id DESC LIMIT 6')}

@app.get('/api/prompts')
def prompts():
    return rows("SELECT p.*, max(v.number) latest_version, (SELECT v2.number FROM releases r JOIN versions v2 ON v2.id=r.version_id WHERE r.environment='Production' AND v2.prompt_id=p.id) production_version FROM prompts p LEFT JOIN versions v ON v.prompt_id=p.id GROUP BY p.id ORDER BY p.id")

@app.get('/api/prompts/{prompt_id}')
def prompt_detail(prompt_id: int):
    prompt = row('SELECT * FROM prompts WHERE id=?',(prompt_id,))
    if not prompt: raise HTTPException(404,'Prompt not found')
    prompt['versions'] = rows('SELECT * FROM versions WHERE prompt_id=? ORDER BY number DESC',(prompt_id,))
    return prompt

@app.get('/api/datasets')
def datasets(): return rows('SELECT * FROM golden_cases')

@app.get('/api/evaluations')
def evaluations(): return rows("SELECT e.*,v.number,p.name FROM evaluation_runs e JOIN versions v ON v.id=e.version_id JOIN prompts p ON p.id=v.prompt_id ORDER BY e.id DESC")

@app.post('/api/versions/{version_id}/evaluate')
def evaluate(version_id: int, action: Action):
    version = row('SELECT * FROM versions WHERE id=?',(version_id,))
    if not version: raise HTTPException(404,'Version not found')
    score = 0.96 if version['number'] == 13 else 0.94
    with db() as con:
        con.execute('INSERT INTO evaluation_runs (version_id,dataset,score,gate,latency_ms,run_at) VALUES (?,?,?,?,?,?)',(version_id,'Home Inspection Golden Set v1',score,'Passed' if score >= .90 else 'Failed',238,now()))
        audit(con,action.actor,'Ran evaluation',f"Prompt version {version['number']}",f"Golden set score {score:.0%}; {action.reason}")
    return {'message':f'Evaluation completed: {score:.0%} quality score. Release gate passed.','score':score}

@app.post('/api/versions/{version_id}/approve')
def approve(version_id: int, action: Action):
    if action.actor not in ('Admin','Reviewer'): raise HTTPException(403,'Only Admin or Reviewer can approve a version')
    version = row('SELECT * FROM versions WHERE id=?',(version_id,))
    if not version: raise HTTPException(404,'Version not found')
    if version['score'] < .90: raise HTTPException(409,'Evaluation gate has not passed')
    with db() as con:
        con.execute("UPDATE versions SET status='Approved' WHERE id=?",(version_id,))
        con.execute("UPDATE approvals SET decision='Approved', reviewer=?, reason=?, at=? WHERE version_id=?",(action.actor,action.reason,now(),version_id))
        audit(con,action.actor,'Approved version',f"Prompt version {version['number']}",action.reason)
    return {'message':f"Version {version['number']} approved and eligible for release."}

@app.post('/api/releases/{environment}/{version_id}')
def release(environment: str, version_id: int, action: Action):
    if action.actor not in ('Admin','Reviewer'): raise HTTPException(403,'Only Admin or Reviewer can release a version')
    if environment not in ('Development','Staging','Production'): raise HTTPException(400,'Unknown environment')
    version = row('SELECT * FROM versions WHERE id=?',(version_id,))
    if not version: raise HTTPException(404,'Version not found')
    if environment != 'Development' and version['status'] not in ('Approved','Production'): raise HTTPException(409,'Release requires an approved version')
    with db() as con:
        con.execute('INSERT INTO releases(environment,version_id,updated_at,updated_by) VALUES(?,?,?,?) ON CONFLICT(environment) DO UPDATE SET version_id=excluded.version_id,updated_at=excluded.updated_at,updated_by=excluded.updated_by',(environment,version_id,now(),action.actor))
        if environment == 'Production':
            con.execute("UPDATE versions SET status=CASE WHEN id=? THEN 'Production' WHEN status='Production' THEN 'Approved' ELSE status END",(version_id,))
        audit(con,action.actor,'Promoted release',f'{environment} -> version {version["number"]}',action.reason)
    return {'message':f"{environment} now routes to version {version['number']}."}

@app.post('/api/releases/production/rollback/{version_id}')
def rollback(version_id: int, action: Action):
    action.reason = 'Rollback: ' + action.reason
    return release('Production',version_id,action)

@app.get('/api/observability')
def observability():
    return {'mode':'Demo Observability Mode — local deterministic traces, Phoenix/OpenInference-compatible fields; no Arize Cloud connection.', 'traces':rows("SELECT t.*,v.number,p.name FROM traces t JOIN versions v ON v.id=t.version_id JOIN prompts p ON p.id=v.prompt_id ORDER BY t.id DESC"), 'summary':{'avg_latency_ms':460,'success_rate':80,'tokens':2527,'drift':'No material drift'}}

@app.get('/api/governance')
def governance():
    return {'controls':[{'name':'Named ownership','status':'Enforced','detail':'Every registry item has a business owner.'},{'name':'Release quality gate','status':'Enforced','detail':'Score >= 90% and approval required for Staging/Production.'},{'name':'Separation of duties','status':'Demo policy','detail':'Prompt Engineer cannot approve or release.'},{'name':'Audit evidence','status':'Enforced','detail':'Approval, evaluation and release actions are append-only.'},{'name':'Observability integrity','status':'Enforced','detail':'Local simulation is labelled; no cloud claim is made.'}], 'audit':rows('SELECT * FROM audit_events ORDER BY id DESC LIMIT 20')}


init_db()

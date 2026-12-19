#!/usr/bin/env python3
"""Inspect this repo manifest without installing anything. Plan is dry-run only."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MANIFEST=ROOT/"manifest.json"
REQUIRED={"id","name","category","type","tier","activation","context_burden","profiles","profile_tiers","purpose","upstream_url","install","license","activity","why_chosen","alternatives_rejected","risk","audit_status"}
TIERS={"required","recommended","default","optional","watchlist","rejected"}
PROFILE_TIERS={"default","optional","watchlist","rejected"}
def load(path=MANIFEST): return json.loads(Path(path).read_text(encoding="utf-8"))
def entries(m): return list(m.get("entries",[]))
def validate(m):
    errors=[]; seen=set(); profiles=set(m.get("profiles",{}))
    if m.get("schema_version")!=2: errors.append("schema_version must be 2")
    if not profiles: errors.append("profiles empty")
    if not entries(m): errors.append("entries empty")
    for i,e in enumerate(entries(m)):
        label=e.get("id",f"entry {i}")
        missing=sorted(REQUIRED-set(e)); 
        if missing: errors.append(f"{label}: missing {', '.join(missing)}")
        if e.get("id") in seen: errors.append(f"{label}: duplicate id")
        seen.add(e.get("id"))
        if e.get("tier") not in TIERS: errors.append(f"{label}: invalid tier {e.get('tier')!r}")
        unknown=sorted(set(e.get("profiles",[]))-profiles)
        if unknown: errors.append(f"{label}: unknown profiles {unknown}")
        pt=e.get("profile_tiers",{})
        if set(pt)!=set(e.get("profiles",[])): errors.append(f"{label}: profile_tiers keys must match profiles")
        bad=[v for v in pt.values() if v not in PROFILE_TIERS]
        if bad: errors.append(f"{label}: invalid profile tiers {bad}")
        if not str(e.get("upstream_url","")).startswith("https://"): errors.append(f"{label}: upstream_url must be https")
        if not isinstance(e.get("install"),dict) or not e["install"].get("method"): errors.append(f"{label}: install.method required")
        blob=json.dumps(e)
        if re.search(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})",blob): errors.append(f"{label}: secret-like value")
    # lean caps
    req=[e for e in entries(m) if e.get("tier") in ("required","recommended")]
    if m.get("repo",{}).get("name")=="agent-essentials" and len(req)>8: errors.append("essentials required+recommended exceeds lean cap 8")
    for p in profiles:
        d=[e for e in entries(m) if e.get("profile_tiers",{}).get(p)=="default"]
        if len(d)>5: errors.append(f"{p}: default set exceeds lean cap 5")
    return errors
def selected(m,profile=None,tier=None):
    out=entries(m)
    if profile: out=[e for e in out if profile in e.get("profiles",[])]
    if tier: out=[e for e in out if e.get("tier")==tier or e.get("profile_tiers",{}).get(profile)==tier]
    return sorted(out,key=lambda e:(e["category"],e["name"].lower()))
def main():
    ap=argparse.ArgumentParser(description=__doc__); sub=ap.add_subparsers(dest="cmd")
    sub.add_parser("validate"); sub.add_parser("profiles")
    lp=sub.add_parser("list"); lp.add_argument("--profile"); lp.add_argument("--tier")
    sp=sub.add_parser("show"); sp.add_argument("entry_id")
    pp=sub.add_parser("plan"); pp.add_argument("--profile"); pp.add_argument("--include-optional",action="store_true")
    a=ap.parse_args(); m=load()
    if a.cmd=="validate":
        errs=validate(m)
        if errs:
            [print("ERROR:",e,file=sys.stderr) for e in errs]; return 1
        print(f"Manifest valid: {len(entries(m))} entries, {len(m.get('profiles',{}))} profiles"); return 0
    if a.cmd=="profiles":
        for name,p in m.get("profiles",{}).items():
            items=selected(m,name); d=len([e for e in items if e["profile_tiers"].get(name)=="default"])
            print(f"{name}\t{len(items)} entries\t{d} default\t{p.get('description','')}")
        if not m.get("profiles"): pass
        # essentials has no profile tiers; show tiers
        from collections import Counter
        print("tiers",dict(Counter(e["tier"] for e in entries(m)))); return 0
    if a.cmd=="list":
        for e in selected(m,a.profile,a.tier): print(f"{e['id']}\t{e['tier']}\t{e['category']}\t{e['name']}")
        return 0
    if a.cmd=="show":
        for e in entries(m):
            if e["id"]==a.entry_id: print(json.dumps(e,indent=2)); return 0
        print("unknown entry",file=sys.stderr); return 2
    if a.cmd=="plan":
        print("Dry run only. No commands were executed.\n")
        if a.profile:
            items=[e for e in selected(m,a.profile) if e["profile_tiers"].get(a.profile)=="default" or (a.include_optional and e["profile_tiers"].get(a.profile)=="optional")]
        else:
            items=[e for e in entries(m) if e["tier"] in ("required","recommended") or (a.include_optional and e["tier"]=="optional")]
        for e in items:
            print(f"## {e['name']} ({e['id']})\nType: {e['type']} | Tier: {e['tier']} | Activation: {e['activation']}\nUpstream: {e['upstream_url']}\nMethod: {e['install'].get('method','')}")
            if e["install"].get("command"): print("Command to review:",e["install"]["command"])
            if e["install"].get("notes"): print("Notes:",e["install"]["notes"])
            print("Audit:",e["audit_status"],"\n")
        return 0
    ap.print_help(); return 2
if __name__=="__main__": raise SystemExit(main())

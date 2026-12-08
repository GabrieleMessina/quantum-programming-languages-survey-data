"""Verify the S1 release using Python 3.9+ (standard library only)."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TABLES = ['evidence_register', 'cell_sources', 'criteria', 'family_records',
          'guarantee_passports', 'worked_passports', 'historical_locators', 'source_catalog']
PAYLOAD = {'README.txt', 'LICENSE.txt', 'CITATION.cff', 'validate.py', 'data_dictionary.csv'} | {n + '.csv' for n in TABLES}
DIMS = {'CTRL', 'QHO', 'OWN', 'UC', 'ENT', 'VER', 'FLOW', 'COST'}

def require(test, message):
    if not test:
        raise ValueError(message)

def content_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def load_table(name):
    with (ROOT / (name + '.csv')).open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream, strict=True)
        headers = reader.fieldnames or []
        require(len(set(headers)) == len(headers) and all(headers), 'Invalid header in ' + name)
        rows = list(reader)
        require(rows and all(None not in r and None not in r.values() for r in rows), 'Invalid row in ' + name)
        return headers, rows

def index(rows, *columns):
    result = {}
    for row in rows:
        key = tuple(row[c] for c in columns)
        require(all(key) and key not in result, 'Duplicate or empty key: ' + str(key))
        result[key] = row
    return result

def keys(field):
    return [v.strip() for v in field.split(';') if v.strip()]

def verify_data(m):
    data = {n: load_table(n) for n in TABLES}
    dd = index(load_table('data_dictionary')[1], 'file', 'field')
    require(set(dd) == {(n + '.csv', h) for n, (headers, _) in data.items() for h in headers}, 'Dictionary and CSV headers differ')
    rows = {n: t[1] for n, t in data.items()}
    cells = {key[0]: r for key, r in index(rows['evidence_register'], 'cell_id').items()}
    sources = {key[0]: r for key, r in index(rows['source_catalog'], 'source_key').items()}
    index(rows['source_catalog'], 'reference_number')
    families = {key[0]: r for key, r in index(rows['family_records'], 'family_id').items()}
    rules = {key[0]: r['criterion'] for key, r in index(rows['criteria'], 'dimension').items()}
    require(set(rules) == DIMS and len(families) == m['families'], 'Dimension or family count differs')
    require(set(cells) == {f+'-'+d for f in families for d in DIMS}, 'Family/dimension grid incomplete')
    require(len(cells) == m['cells'] and dict(Counter(r['code'] for r in cells.values())) == m['counts'], 'Classification totals differ')
    pairs = index(rows['cell_sources'], 'cell_id', 'source_key')
    require(len(pairs) == m['cell_source_associations'] and len({k for _, k in pairs}) == m['unique_cell_sources'], 'Source association totals differ')
    require(len(sources) == m['bibliographic_entries'], 'Bibliography count differs')
    require(dict(Counter(r['locator_status'] for r in pairs.values())) == m['locator_origins'], 'Locator totals differ')
    require(set(pairs) == {(i, k) for i, r in cells.items() for k in keys(r['source_keys'])}, 'Register/source join differs')
    for (i,k), r in pairs.items():
        require(k in sources and r['reference_number'] == sources[k]['reference_number'] and r['source_urls'] == sources[k]['urls'], 'Source identity differs at '+i+'/'+k)
        require(r['source_locator'] and r['source_role'], 'Missing source locator/role at '+i+'/'+k)
    for i, r in cells.items():
        f, d = i.split('-')
        require(d == r['dimension'] and r['family'] == families[f]['family'] and r['criterion'] == rules[d], 'Family/criterion mismatch at '+i)
        require(r['manuscript_evidence_passage'] == families[f]['record_passage'], 'Family passage differs at '+i)
        require(r['register_version'] == m['version'] and r['register_date'] == m['date'], 'Release metadata differs at '+i)
        require((r['code'] == '?') == bool(r['closure_condition'].strip()), 'Closure condition mismatch at '+i)
        require(all(r[k].strip() for k in ('claim_component','claim_version','scope_kind','evidence_kind','decision_basis')), 'Missing scope or basis at '+i)
        require((d == 'UC' and r['code'] == '+') == bool(r['uc_subtype']), 'Unexpected UC subtype at '+i)
        require(not r['uc_subtype'] or set(r['uc_subtype'].split('/')) <= {'INV','CAU','AU'}, 'Invalid UC subtype at '+i)
        linked = [pairs[i,k] for k in keys(r['source_keys'])]
        require(r['source_locators'] == ' | '.join(x['source_key']+': '+x['source_locator'] for x in linked), 'Locator summary differs at '+i)
    hs = index(rows['historical_locators'], 'cell_id')
    require({k[0] for k in hs} == set(cells), 'Historical ID mismatch')
    for (i,), r in hs.items():
        mapping = json.loads(r['historical_source_mapping_json'])
        require(isinstance(mapping, dict), 'Invalid historical mapping at '+i)
    for (i,k), r in pairs.items():
        if r['historical_source_id']:
            item = json.loads(hs[i,]['historical_source_mapping_json'])[r['historical_source_id']]
            require(item[0] == k and item[1]['url'] == r['historical_locator_edition_url'], 'Historical source mismatch at '+i+'/'+k)
    gp = index(rows['guarantee_passports'], 'passport_id')
    wp = index(rows['worked_passports'], 'passport_id')
    require(len(gp) == m['representative_passports'] and {r['family_id'] for r in gp.values()} == set(families), 'Passport family coverage differs')
    require(len(wp) == m['worked_passports'] and set(wp) <= set(gp), 'Worked passport identity differs')
    for k, r in wp.items():
        require(all(gp[k][h] == v for h,v in r.items()), 'Worked passport differs: '+k[0])
        json.loads(r['fields_tex_json'])
    linked = set()
    for r in gp.values():
        ids = keys(r['related_cell_ids'])
        require(all(r[k].strip() for k in ['L_component','v_version','P_property','S_fragment','A_assumptions','M_mechanism','E_evidence','C_context']), 'Incomplete passport: '+r['passport_id'])
        require(ids and all(i.startswith(r['family_id']+'-') and cells[i]['code']=='+' for i in ids), 'Invalid passport cell link')
        require(set(keys(r['source_keys'])) <= {k for i in ids for k in keys(cells[i]['source_keys'])}, 'Invalid passport source link')
        linked.update(ids)
    require(len(linked) == m['passport_coverage']['matrix_cells_linked_by_selected_claims'], 'Passport coverage differs')
    return cells

def check_source(path, cells):
    tex = path.read_text(encoding='utf-8-sig')
    entries = re.findall(r'\\hyperlink\{(F\d\d-[A-Z]+)\}\{([^}]+)\}',tex)
    profiles = re.findall(r'\\hypertarget\{(F\d\d-[A-Z]+)\}\{\\textsf\{[A-Z]+\}\} ([^~]+)~\\cite\{([^}]+)\}',tex)
    require(len(entries)==len(cells) and dict(entries)=={i:r['uc_subtype'] or r['code'] for i,r in cells.items()}, 'LaTeX matrix differs')
    require(len(profiles)==len(cells) and {i:(v,k) for i,v,k in profiles}=={i:((r['code']+' '+r['uc_subtype']).strip(), ','.join(keys(r['source_keys']))) for i,r in cells.items()}, 'LaTeX cell profiles differ')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tex',type=Path,help='Exact manuscript source for this release')
    parser.add_argument('--pdf',type=Path,help='Exact compiled manuscript PDF')
    parser.add_argument('--refresh-hashes',action='store_true',help='After checking a new final build, refresh byte hashes in manifest.json; requires --tex and --pdf')
    args=parser.parse_args()
    manifest=ROOT/'manifest.json'
    m=json.loads(manifest.read_text(encoding='utf-8'))
    cells=verify_data(m)
    require({r['name'] for r in m['files']}==PAYLOAD and len(m['files'])==len(PAYLOAD),'Manifest file list differs')
    if args.refresh_hashes:
        require(args.tex and args.pdf,'Refreshing hashes requires both --tex and --pdf')
    if args.tex:
        check_source(args.tex,cells)
    if args.pdf:
        require(args.pdf.open('rb').read(5)==b'%PDF-', 'Invalid PDF header')
    for key,path in [('revised_manuscript_sha256',args.tex),('revised_pdf_sha256',args.pdf)]:
        if path:
            digest=content_hash(path)
            if args.refresh_hashes:m[key]=digest
            else:require(digest==m[key],'Manuscript file SHA-256 mismatch: '+str(path))
    for f in m['files']:
        p=ROOT/f['name']
        if args.refresh_hashes:
            f.update(sha256=content_hash(p),bytes=p.stat().st_size)
        else:
            require(content_hash(p)==f['sha256'] and p.stat().st_size==f['bytes'],'Payload mismatch: '+f['name'])
    if args.refresh_hashes:
        temp=manifest.with_suffix('.json.tmp')
        temp.write_bytes((json.dumps(m,indent=2,ensure_ascii=False)+'\n').encode())
        temp.replace(manifest)
    print(f"OK: S1 {m['version']}, {len(cells)} cells, {m['cell_source_associations']} cell-source links, {m['representative_passports']} passports, {len(m['files'])} payload files.")
if __name__=='__main__':
    main()


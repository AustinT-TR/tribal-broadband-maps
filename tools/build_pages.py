import json
T=open('/home/claude/tribal-broadband-maps/tools/tpl.html').read()
S={'az':dict(ST='AZ',STATE='Arizona',CFG=dict(state='Arizona',center=[34.3,-111.7],zoom=7,bounds=[[31.3,-114.8],[37,-109]],r2='Dec 7, 2026',attr='FCC, ACA, Census TIGER'),
  DATES='''<div class="lab">Round 2 key dates</div>
    <div class="dates">
      <div><b>Dec 11</b>ACA challenge portal demo webinar</div>
      <div><b>Dec 18</b>Readiness acknowledgement due, 11:59 pm AZ</div>
      <div><b>45 days</b>Challenge window: locations can only be removed</div>
      <div><b>Apr 2027</b>Round 2 applications expected to open</div>
    </div>''',SOURCES='FCC Broadband Map (Jun 2026), Funding Map (Nov 25), ACA Round 2 list (Dec 7), Census 2020.'),
 'mn':dict(ST='MN',STATE='Minnesota',CFG=dict(state='Minnesota',center=[46.7,-94.3],zoom=6.5,bounds=[[43.4,-97.3],[49.4,-89.5]],r2='',r2note='Round 2 list expected Dec 14',attr='FCC, MN DEED, Census TIGER'),
  DATES='''<div class="lab">Round 2 key dates (MN)</div>
    <div class="dates">
      <div><b>Dec 14</b>Location list and challenge instructions publish; OBD webinar 10 am CT</div>
      <div><b>Jan 28</b>45 day challenge window closes</div>
      <div><b>Mar 1</b>Challenge adjudication ends</div>
      <div><b>90 days</b>Round 2 application window, after NTIA sets funding</div>
    </div>''',SOURCES='FCC Broadband Map (Jun 2026), Funding Map (Nov 25), MN DEED Supplemental BEAD timeline, Census 2020.'),
 'nm':dict(ST='NM',STATE='New Mexico',CFG=dict(state='New Mexico',center=[34.6,-106.6],zoom=7,bounds=[[31.3,-109.1],[37,-103]],r2='',r2note='no Round 2 list published yet',attr='FCC, OBAE, Census TIGER'),
  DATES='''<div class="lab">NM BEAD status</div>
    <div class="dates">
      <div><b>Jan 27</b>NTIA approved NM Final Proposal (31 awards, about $382M)</div>
      <div><b>Jul 1</b>OBAE rescinded Resound Networks awards</div>
      <div><b>Oct 14</b>First NM BEAD grant agreement signed (Kit Carson)</div>
      <div><b>$293M</b>Remaining BEAD funds, pending NTIA guidance. No Round 2 list yet.</div>
    </div>''',SOURCES='FCC Broadband Map (Jun 2026), Funding Map (Nov 25), OBAE Final Proposal files, Census 2020.'),
 'wa':dict(ST='WA',STATE='Washington',CFG=dict(state='Washington',center=[47.4,-120.6],zoom=7,bounds=[[45.5,-124.8],[49.1,-116.9]],r2='WSBO, Nov 20, 2026',attr='FCC, WSBO, Census TIGER'),
  DATES='''<div class="lab">Round 2 key dates (WA)</div>
    <div class="dates">
      <div><b>Nov 20</b>WSBO published the list and opened challenges</div>
      <div><b>Jan 4</b>Challenge deadline, 5 pm PST. Tribal governments can challenge.</div>
      <div><b>Next</b>WSBO adjudicates, NTIA sets funding, then a 90 day Round 2 application window</div>
    </div>''',SOURCES='FCC Broadband Map (Jun 2026), Funding Map (Nov 25), WSBO Supplemental BSL list (Nov 20), Census 2020.')}
for k,v in S.items():
    sw=''.join(f'<a href="../{x}/"{" aria-current=\"page\"" if x==k else ""}>{S[x]["STATE"]}</a>' for x in S)
    h=T.replace('%%CFG%%',json.dumps(v['CFG'])).replace('%%SWITCH%%',sw)
    for p in ['ST','STATE','DATES','SOURCES']: h=h.replace('%%'+p+'%%',v[p])
    assert '%%' not in h
    open(f'/home/claude/tribal-broadband-maps/{k}/index.html','w').write(h)
print('ok')
# Builds portfolio/analyst.html (business analyst / BI / reporting positioning) from portfolio/index.html.
# Run from the repo root after every edit to index.html: python3 -I _tools/build_analyst.py
s=open('portfolio/index.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep('<meta property="og:title" content="Dan T. · Paid Search Manager, Analyst &amp; Specialist">','<meta property="og:title" content="Dan T. · Business Analyst · BI · Reporting">')
rep('<meta property="og:description" content="Live dashboards, Python tools for Google Ads and case studies from 15+ years in paid search. Click any demo and every filter works.">','<meta property="og:description" content="Live dashboards, tested automated reporting and Python tools that turn messy marketing and e-commerce data into decisions.">')
rep('<meta property="og:url" content="https://danreed001-droid.github.io/ff/portfolio/">','<meta property="og:url" content="https://danreed001-droid.github.io/ff/portfolio/analyst.html">')
rep('<meta property="og:image" content="https://danreed001-droid.github.io/ff/portfolio/img/og.jpg">','<meta property="og:image" content="https://danreed001-droid.github.io/ff/portfolio/img/og-analyst.jpg">')
rep('<title>Dan T. | Paid Search Manager · Analyst · Specialist</title>','<title>Dan T. | Business Analyst · BI · Reporting</title>')
rep('content="Dan T.: paid search manager, analyst and specialist. Google Ads, Microsoft Ads and Shopping, with live dashboards,','content="Dan T.: business analyst, BI and reporting analyst with a marketing and ecommerce background. Live dashboards,')
rep('content="Dan T. portfolio: paid search, Google Ads PPC, SEM,','content="Dan T. portfolio: business analyst, business intelligence, reporting, KPI and variance analysis, paid search,')
rep('aria-label="Search box: paid search manager, analyst or specialist"','aria-label="Search box: business analyst, BI analyst or reporting analyst"')
rep('data-q=\'["paid search manager","paid search analyst","paid search specialist","marketing manager"]\'>paid search manager · analyst · specialist</span>',
    'data-q=\'["business analyst","business intelligence analyst","reporting analyst","marketing analyst"]\'>business analyst · BI · reporting</span>')
rep('· Dan T. · Paid search manager · analyst · specialist</span>','· Dan T. · Business analyst · BI · reporting</span>')
rep('<span>turns ad spend and messy data into decisions people act on.</span>','<span>turns messy data into decisions people act on.</span>')
rep('<p class="desc">Paid search manager, analyst and specialist. I run and report on Google Ads, Microsoft Ads and Shopping campaigns, and I build my own dashboards, automated reports and Python tools',
    '<p class="desc">Business analyst with a marketing and ecommerce background. I answer what moved, why, and what to do next, and I build my own dashboards, automated reports and Python tools')
rep('<span>Google Ads &amp; Microsoft Ads</span><span>Search-term mining</span><span>Dashboards that recompute live</span><span>Python automation</span>',
    '<span>Dashboards that recompute live</span><span>KPI &amp; variance analysis</span><span>Data checks &amp; corrections</span><span>Python automation</span>')
rep('<small>5 tools for search ads</small>','<small>5 automation tools</small>')
rep('<span class="chip g">Paid Search Manager</span><span class="chip g">Paid Search Analyst</span><span class="chip g">Paid Search Specialist</span><span class="chip">Google Ads / PPC / SEM</span>',
    '<span class="chip g">Business Analyst</span><span class="chip g">BI Analyst</span><span class="chip g">Reporting Analyst</span><span class="chip">Marketing &amp; ecommerce analytics</span>')
rep('<span>Python tools that automate search ad work</span>','<span>Python tools that replace manual spreadsheet work</span>')

# The fit: business analyst / BI / reporting cards
a=s.index('<div class="fit">');b=s.index('</div>\n</div></section>',a)
s=s[:a]+'''<div class="fit">
    <article>
      <span class="seat">Business analyst</span>
      <h3>Turns a business question into a decision</h3>
      <ul>
        <li><b>A ranked Monday watch list</b>: which segment moved, how much money is at stake, what to check first</li>
        <li><b>Segment teardowns</b> that split a total-site number into the sites, channels and vendors driving it</li>
        <li><b>A 90-day plan</b> with a weekly scorecard, clear targets and simple test-and-cut rules</li>
      </ul>
      <div class="go"><a href="#cases">Case studies</a><a href="#dashboards">Dashboards</a></div>
    </article>
    <article>
      <span class="seat">BI &amp; dashboards</span>
      <h3>Builds the views people open every week</h3>
      <ul>
        <li><b>Live dashboards</b> where every filter recomputes revenue, margin, ROAS and CPC in the browser</li>
        <li><b>Hourly pacing</b> against the same day last year, so a problem is caught the same day</li>
        <li><b>Treemaps, waterfalls, heatmaps and driver views</b>, fed by Google Sheets and Colab pipelines</li>
      </ul>
      <div class="go"><a href="#dashboards">Dashboards</a><a href="#tools">Python tools</a></div>
    </article>
    <article>
      <span class="seat">Reporting &amp; data quality</span>
      <h3>Makes the numbers hold up in the meeting</h3>
      <ul>
        <li><b>698 automated tests</b> guarding the numbers, and every figure traceable to its source</li>
        <li><b>Peer-relative flags</b>, so one site-wide swing is reported once, not twenty times</li>
        <li><b>Caught and published a correction</b> to my own numbers, with the before and after</li>
      </ul>
      <div class="go"><a href="#ai">How I work</a><a href="#skills">Skills</a></div>
    </article>
  '''+s[b:]
rep('<h2>Manager, analyst or specialist: the proof for each</h2>','<h2>Business, BI or reporting analyst: the proof for each</h2>')

# Dashboards first: move the dashboards section above the fit section, and in the menu
fa=s.index('<section id="fit"');fb=s.index('</section>',fa)+len('</section>\n')
da=s.index('<section id="dashboards"');db=s.index('</section>',da)+len('</section>\n')
assert fb<=da
fit,dash=s[fa:fb],s[da:db]
s=s[:fa]+dash+s[fb:da]+fit+s[db:]
rep('    <a href="#fit" data-c="red"><i></i>Fit</a>\n    <a href="#dashboards" data-c="green"><i></i>Dashboards</a>\n',
    '    <a href="#dashboards" data-c="green"><i></i>Dashboards</a>\n    <a href="#fit" data-c="red"><i></i>Fit</a>\n')

rep('<h2>Five tools that do the slow parts of search advertising</h2>','<h2>Five Python tools that turn hours of spreadsheet work into one run</h2>')

# Skills: analysis first, marketing domain last
k=s.index('<div class="skills">')+len('<div class="skills">\n')
blocks=[];i=k
for _ in range(3):
    j=s.index('</ul></div>',i)+len('</ul></div>\n');blocks.append(s[i:j]);i=j
assert 'Paid search and marketing' in blocks[0],blocks[0][:60]
blocks[0]=blocks[0].replace('<h3>Paid search and marketing</h3>','<h3>Marketing and ecommerce domain</h3>')
s=s[:k]+blocks[1]+blocks[2]+blocks[0]+s[i:]

rep('<p>Open to Paid Search Manager, Analyst and Specialist roles.','<p>Open to Business Analyst, BI Analyst and Reporting Analyst roles.')
for bad in ['Paid Search Manager','Paid Search Analyst','Paid Search Specialist','paid search manager','Paid search manager']:
    assert bad not in s,bad
open('portfolio/analyst.html','w',encoding='utf-8').write(s)
print('ok',len(s))

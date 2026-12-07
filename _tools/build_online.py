# Builds portfolio/online.html (online marketing positioning) from portfolio/index.html (paid search positioning).
import re
s=open('portfolio/index.html',encoding='utf-8').read()
R=[
('<meta property="og:title" content="Dan T. · Paid Search Manager, Analyst &amp; Specialist">','<meta property="og:title" content="Dan T. · Online Marketing Manager, Analyst &amp; Specialist">'),
('<meta property="og:description" content="Live dashboards, Python tools for Google Ads and case studies from 15+ years in paid search. Click any demo and every filter works.">','<meta property="og:description" content="Live dashboards, Python and AI tools and case studies across search, shopping and social, from 15+ years in online marketing.">'),
('<meta property="og:url" content="https://danreed001-droid.github.io/ff/portfolio/">','<meta property="og:url" content="https://danreed001-droid.github.io/ff/portfolio/online.html">'),
('<meta property="og:image" content="https://danreed001-droid.github.io/ff/portfolio/img/og.jpg">','<meta property="og:image" content="https://danreed001-droid.github.io/ff/portfolio/img/og-online.jpg">'),
('<title>Dan T. | Paid Search Manager · Analyst · Specialist</title>','<title>Dan T. | Online Marketing Manager · Analyst · Specialist</title>'),
('content="Dan T.: paid search manager, analyst and specialist. Google Ads, Microsoft Ads and Shopping, with live dashboards,','content="Dan T.: online marketing manager, analyst and specialist. Search, shopping and social campaigns, with live dashboards,'),
('content="Dan T. portfolio: paid search, Google Ads PPC, SEM,','content="Dan T. portfolio: online marketing, digital marketing, Google Ads, SEM, paid social,'),
('aria-label="Search box: paid search manager, analyst or specialist"','aria-label="Search box: online marketing manager, analyst or specialist"'),
('data-q=\'["paid search manager","paid search analyst","paid search specialist","marketing manager"]\'>paid search manager · analyst · specialist</span>','data-q=\'["online marketing manager","online marketing analyst","online marketing specialist","marketing manager"]\'>online marketing manager · analyst · specialist</span>'),
('· Dan T. · Paid search manager · analyst · specialist</span>','· Dan T. · Online marketing manager · analyst · specialist</span>'),
('<p class="desc">Paid search manager, analyst and specialist. I run and report on Google Ads, Microsoft Ads and Shopping campaigns,','<p class="desc">Online marketing manager, analyst and specialist. I plan, run and measure search, shopping and social campaigns,'),
('<span>Google Ads &amp; Microsoft Ads</span><span>Search-term mining</span>','<span>Search, shopping &amp; social</span><span>Campaign testing</span>'),
('<span class="chip g">Paid Search Manager</span><span class="chip g">Paid Search Analyst</span><span class="chip g">Paid Search Specialist</span><span class="chip">Google Ads / PPC / SEM</span>',
 '<span class="chip g">Online Marketing Manager</span><span class="chip g">Online Marketing Analyst</span><span class="chip g">Online Marketing Specialist</span><span class="chip">Digital marketing · SEM · Paid social</span>'),
('<h3>Hands-on in the accounts</h3>','<h3>Hands-on in the channels</h3>'),
('<li><b>Google Ads, Microsoft Ads and Shopping</b>: non-brand vs brand, CSE, segments and vendors</li>','<li><b>Search, shopping, social and local</b>: Google Ads, Microsoft Ads and Shopping day to day; Meta ads and local search in campaign plans</li>'),
('<h3>Paid search and marketing</h3>','<h3>Online marketing</h3>'),
('<p>Open to Paid Search Manager, Analyst and Specialist roles.','<p>Open to Online Marketing Manager, Analyst and Specialist roles.'),
]
for a,b in R:
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
for bad in ['Paid Search Manager','Paid Search Analyst','Paid Search Specialist','paid search manager','Paid search manager']:
    assert bad not in s,bad
open('portfolio/online.html','w',encoding='utf-8').write(s)
print('ok',len(s))

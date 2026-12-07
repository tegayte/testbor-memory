import re,sys,html
s=open(sys.argv[1],encoding='utf-8').read()
def m(mo):
    t=mo.group(0)
    t=re.sub(r'<mfenced[^>]*open="\{"[^>]*>','{',t)
    t=re.sub(r'</mfenced>','}',t)  # approx
    t=re.sub(r'<mfrac>','[frac ',t); t=t.replace('</mfrac>',']')
    t=re.sub(r'<msup>','[sup ',t); t=t.replace('</msup>',']')
    t=re.sub(r'<[^>]+>','',t)
    return '«'+html.unescape(t)+'»'
s=re.sub(r'<math.*?</math>',m,s,flags=re.S)
s=re.sub(r'<img[^>]*>',lambda x:'[IMG '+x.group(0)[:200]+']',s)
s=re.sub(r'</(p|tr|li|div)>','\n',s)
s=re.sub(r'<td[^>]*>',' | ',s)
s=re.sub(r'<(?!IMG)[^>]+>','',s)
print(html.unescape(s))

"""Builds ../index.html from the design template, page.js, extra.css and body.html. Run: python3 src/build.py"""
import re,json,urllib.request,pathlib
here=pathlib.Path(__file__).resolve().parent
L=(here/"template.html").read_text().split("\n")
idx=lambda s,a=0:next(i for i in range(a,len(L)) if L[i].startswith(s))
st,sc=idx("</style>"),idx("<script>"); body=idx("<body>"); hdr=idx('<header class="wrap">')
css="\n".join(L[idx("<style>")+1:st])
# rules that only served a page with scripts off
css=re.sub(r"/\* Without the script the browser draws.*?\n}\n","",css,flags=re.S)
css="\n".join(l for l in css.split("\n") if "html:not(.js)" not in l and not l.startswith((".still{","input.tick{",".row:has(")) and "Same popover without" not in l and "Without the script" not in l)
tilt=".flag:hover{transform:rotate(-2deg) skewY(1.5deg)}\n"
assert tilt in css; css=css.replace(tilt,"") # the live version waves instead
extra=(here/"extra.css").read_text()
markup=(here/"body.html").read_text()
burst=next(l for l in L if 'id="go"' in l)
burst=burst[burst.index("<button"):burst.index("</button>")+9]
burst=re.sub(r' data-ask="[^"]*"| aria-label="[^"]*"',"",burst).replace('id="go"','id="go" aria-describedby="peek"')
defs="\n".join(l for l in L[body+1:hdr] if not l.startswith("<symbol"))
defs=defs.replace("</defs></svg>",'<linearGradient id="ripple" x2=".9" spreadMethod="repeat"><stop offset="0" stop-color="#3a2438" stop-opacity="0"/><stop offset=".28" stop-color="#3a2438" stop-opacity=".2"/><stop offset=".52" stop-color="#fff" stop-opacity="0"/><stop offset=".76" stop-color="#fff" stop-opacity=".34"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs></svg>')
assert 'id="ripple"' in defs
sym=[l for l in L[body+1:hdr] if l.startswith("<symbol")]
def rec(url):
    t=urllib.request.urlopen("https://cdn.jsdelivr.net/npm/@iconify-icons/"+url).read().decode()
    return json.loads(re.search(r"const data = (\{.*?\n\});",t,re.S).group(1))
cache=here/"icons.json"
if cache.exists(): icons=json.loads(cache.read_text())
else:
    icons={k:rec("logos@2.0.8/data/"+u) for k,u in {"slack":"s/slack-icon.js","linear":"l/linear-icon.js","google-calendar":"g/google-calendar.js","google-gmail":"g/google-gmail.js"}.items()}
    s=next(x for x in sym if 'id="i-notes"' in x)
    icons["granola"]={"width":40,"height":40,"body":re.sub(r"^<symbol[^>]*>|</symbol>$","",s)}
    cache.write_text(json.dumps(icons))
js=(here/"page.js").read_text().replace("/*ICONS*/{}",json.dumps(icons).replace("<","\\u003c"))
end=idx("</script>",sc)
art=[l for l in L[end+1:] if not l.startswith("<!--")]
head='''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Daily Brief</title>
<meta name="claude:search" content="A one-page morning brief built from a person's own calendar, email, messages and tickets. A painted landscape shows the day's meetings as flags against the clock, with the hours already gone faded. Below it come a ticket per meeting with a Prep me button, one suggested next move, to-dos to tick off, and new updates, each linked to its source app. Shows a made-up sample until its owner connects their apps. Also called a daily digest, morning summary or day planner.">
<style>
'''
out=head+css+"\n"+extra+"</style>\n</head>\n<body>\n"+defs+"\n"+markup.replace("<!--BURST-->",burst)+"\n<script>\n"+js+"</script>\n<!-- The painting and the fonts. Everything you would edit is above this line. -->\n"+"\n".join(art)
assert "\u2014" not in out
(here.parent/"index.html").write_text(out); print(len(out), {k:len(json.dumps(v)) for k,v in icons.items()})

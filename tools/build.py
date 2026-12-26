"""Makes the website pages.

  python3 tools/build.py <app-id>          makes or updates the page of ONE app, and the list on the home page
  python3 tools/build.py <app-id> privacy  also rewrites the privacy page of that ONE app
  python3 tools/build.py check             makes sure every address in tools/addresses.txt still exists

One app never changes the pages of another. Every address stays the same for ever."""
import json, os, sys, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
SITE = json.load(open(R + 'tools/site.json')); N = SITE['name']; e = html.escape
apps = [json.load(open(R + 'tools/apps/' + f)) for f in sorted(os.listdir(R + 'tools/apps')) if f.endswith('.json')]
apps.sort(key=lambda a: a['order'])

def head(title, desc, up, img=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{up}assets/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<header class="top"><a class="brand" href="{up or './'}">{e(N)}</a><nav><a href="{up}#games">Games</a><a href="{up}#apps">Apps</a><a href="{up}support/">Support</a></nav></header>
'''
def foot(up): return f'<footer class="end"><span>{e(N)}</span><a href="{up}support/">Support and privacy</a></footer>\n</body>\n</html>\n'
def contact(a={}):  # an app can have its own "email"; otherwise the website's email is used
    m = a.get('email') or SITE.get('email'); return f'<a href="mailto:{m}">{m}</a>' if m else ''
def write(p, s):
    os.makedirs(os.path.dirname(R + p) or R, exist_ok=True); open(R + p, 'w').write(s); print('wrote', p)

def state(a): return f'<a class="get" href="{a["play"]}">Get it on Google Play</a>' if a.get('play') else '<span class="soon">Coming soon to Google Play</span>'

def app_page(a):
    shots = ''.join(f'<img src="img/{i}.webp" alt="{e(t)}" width="{a["shot"][0]}" height="{a["shot"][1]}" loading="lazy">' for i, t in enumerate(a['shots'], 1))
    s = head(a['name'] + ' | ' + N, a['line'], '../') + f'''<main class="app">
<img class="cover" src="img/cover.webp" alt="{e(a['cover'])}" width="1024" height="500">
<div class="intro"><img class="icon" src="img/icon.webp" alt="" width="96" height="96"><div><h1>{e(a['name'])}</h1><p>{e(a['line'])}</p></div>{state(a)}</div>
<div class="shots{' tall' if a['shot'][1] > a['shot'][0] else ''}" tabindex="0" aria-label="Screenshots">{shots}</div>
<div class="about"><div>{''.join('<p>' + e(p) + '</p>' for p in a['about'])}</div><ul>{''.join('<li>' + e(p) + '</li>' for p in a['points'])}</ul></div>
<p class="more"><a href="privacy/">Privacy policy</a><a href="../support/">Get help</a></p>
</main>
'''
    write(a['id'] + '/index.html', s + foot('../'))

# privacy pages carry their own style, so a new look for the website can never break them
STYLE = 'body{font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#1b1e26;background:#fff;margin:0}main{max-width:42rem;margin:0 auto;padding:2.5rem 1.25rem 4rem}h1{font-size:1.9rem;line-height:1.2;margin:0 0 .4rem;letter-spacing:-.02em}h2{font-size:1.15rem;margin:2rem 0 .4rem}p,ul{margin:.4rem 0}ul{padding-left:1.2rem}li{margin:.35rem 0}.d{color:#5b6070}a{color:#1f4fd8}'
def privacy(a):
    body = ''
    for h, parts in a['privacy']:
        body += f'<h2>{e(h)}</h2>\n'
        for p in parts: body += '<ul>' + ''.join('<li>' + e(x) + '</li>' for x in p) + '</ul>\n' if isinstance(p, list) else '<p>' + e(p) + '</p>\n'
    c = contact(a); body += '<h2>Contact</h2>\n<p>' + (f'Questions about privacy? Write to {c}.' if c else 'Questions about privacy? Use the developer contact on the Google Play page of ' + e(a['name']) + '.') + '</p>\n'
    write(a['id'] + '/privacy/index.html', f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(a['name'])} privacy policy</title>
<style>{STYLE}</style>
</head>
<body>
<main>
<h1>{e(a['name'])} privacy policy</h1>
<p class="d">Last updated {a['privacy_date']}</p>
<p>This policy is for the Android app {e(a['name'])} ({a['package']}), made by {e(N)}.</p>
{body}</main>
</body>
</html>
''')

def home():
    def card(a, big): return f'<a class="card{" big" if big else ""}" href="{a["id"]}/"><img src="{a["id"]}/img/cover.webp" alt="{e(a["cover"])}" width="1024" height="500"{"" if big else " loading=lazy"}><span class="t"><b>{e(a["name"])}</b><span>{e(a["line"])}</span></span></a>\n'
    G = [a for a in apps if a['kind'] == 'game']; A = [a for a in apps if a['kind'] == 'app']
    s = head(N, SITE['line'], '') + f'<main>\n<h1 class="hello">{e(SITE["line"])}</h1>\n<section id="games"><h2>Games</h2><div class="grid">\n' + ''.join(card(a, i == 0) for i, a in enumerate(G)) + '</div></section>\n<section id="apps"><h2>Apps</h2><div class="grid three">\n' + ''.join(card(a, 0) for a in A) + '</div></section>\n</main>\n'
    write('index.html', s + foot(''))
    c = contact(); rows = ''.join(f'<li><img src="../{a["id"]}/img/icon.webp" alt="" width="48" height="48" loading="lazy"><b>{e(a["name"])}</b><a href="../{a["id"]}/privacy/">Privacy policy</a></li>' for a in apps)
    write('support/index.html', head('Support | ' + N, 'Help and privacy policies', '../') + f'<main class="help"><h1>Support</h1><p>{"Write to " + c + " and tell us the name of the app, your phone model and what happened." if c else "Use the developer contact on the Google Play page of the app. Tell us your phone model and what happened."}</p><h2>Something you bought is missing?</h2><p>Open the app with the same Google account you paid with and wait a few seconds with the internet on. For refunds, use your order history in Google Play.</p><h2>Privacy policies</h2><ul class="list">{rows}</ul></main>\n' + foot('../'))

if len(sys.argv) < 2: sys.exit(__doc__)
if sys.argv[1] == 'check':
    bad = [l for l in open(R + 'tools/addresses.txt').read().split() if not os.path.exists(R + l + 'index.html')]
    sys.exit('MISSING: ' + ', '.join(bad) if bad else print('all addresses are there'))
a = next((x for x in apps if x['id'] == sys.argv[1]), None) or sys.exit('no such app')
app_page(a)
if 'privacy' in sys.argv or not os.path.exists(R + a['id'] + '/privacy/index.html'): privacy(a)
home()
have = open(R + 'tools/addresses.txt').read().split() if os.path.exists(R + 'tools/addresses.txt') else []
for l in (a['id'] + '/', a['id'] + '/privacy/', 'support/'):
    if l not in have: have.append(l)
open(R + 'tools/addresses.txt', 'w').write('\n'.join(have) + '\n')

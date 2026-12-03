import json
import os
import random
import sys
import urllib.request
from datetime import date

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date weekday contributionCount contributionLevel } }
      }
    }
  }
}
"""
RADIUS = {'FIRST_QUARTILE': 3.6, 'SECOND_QUARTILE': 5.0, 'THIRD_QUARTILE': 6.4, 'FOURTH_QUARTILE': 8.0}
SHADE = {'FIRST_QUARTILE': '#8a8a8a', 'SECOND_QUARTILE': '#b8b8b8', 'THIRD_QUARTILE': '#dedede', 'FOURTH_QUARTILE': '#ffffff'}
MONO = 'ui-monospace,SFMono-Regular,Menlo,Consolas,Liberation Mono,monospace'
SERIF = 'Gelasio,Georgia,Times New Roman,serif'


def fetch(login, token):
    request = urllib.request.Request(
        'https://api.github.com/graphql',
        data=json.dumps({'query': QUERY, 'variables': {'login': login}}).encode(),
        headers={'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get('errors'):
        raise RuntimeError(payload['errors'])
    return payload['data']['user']['contributionsCollection']['contributionCalendar']


def text(x, y, content, size, fill, family=MONO, spacing=2, anchor='start'):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-family="{family}" font-size="{size}" '
            f'letter-spacing="{spacing}" text-anchor="{anchor}">{content}</text>')


def render(calendar):
    weeks = calendar['weeks']
    step = 1440 / max(len(weeks) - 1, 1)
    total = calendar['totalContributions']
    title = f'Contribution sky: {total} contributions in the last year'
    body = [
        '<rect width="1600" height="420" fill="#0a0a0a"/>',
        '<path d="M64 36H1536M64 384H1536" stroke="#fff" stroke-opacity=".2"/>',
        '<path d="M64 36H148M1450 384H1536" stroke="#fff" stroke-width="2"/>',
        text(80, 98, 'CONTRIBUTION SKY', 38, '#f0f0f0', SERIF, 6),
        text(1520, 96, f'{total} IN THE LAST YEAR', 24, '#b4b4b4', anchor='end'),
    ]
    month, last_label = None, -10
    for column, week in enumerate(weeks):
        x = 80 + column * step
        first = date.fromisoformat(week['contributionDays'][0]['date'])
        if first.month != month:
            if month is not None and column - last_label >= 3 and column <= len(weeks) - 3:
                body.append(text(f'{x:.0f}', 360, first.strftime('%b').upper(), 22, '#8c8c8c', spacing=1))
                last_label = column
            month = first.month
        for day in week['contributionDays']:
            y = 140 + day['weekday'] * 30
            level = day['contributionLevel']
            if level == 'NONE':
                body.append(f'<circle cx="{x:.1f}" cy="{y}" r="1.6" fill="#3a3a3a"/>')
                continue
            rng = random.Random(day['date'])
            radius = RADIUS[level]
            body.append(
                f'<g class="tw" style="--d:{rng.uniform(2.4, 6):.1f}s;--s:-{rng.uniform(0, 6):.1f}s">'
                f'<circle cx="{x:.1f}" cy="{y}" r="{radius * 1.9:.1f}" fill="{SHADE[level]}" opacity=".13"/>'
                f'<circle cx="{x:.1f}" cy="{y}" r="{radius}" fill="{SHADE[level]}"/></g>'
            )
    style = ('<style>.tw{animation:tw var(--d) ease-in-out var(--s) infinite}'
             '@keyframes tw{0%,100%{opacity:.45}50%{opacity:1}}'
             '@media (prefers-reduced-motion:reduce){.tw{animation:none}}</style>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="420" viewBox="0 0 1600 420" '
            f'role="img" aria-label="{title}"><title>{title}</title>{style}{"".join(body)}</svg>\n')


def main():
    output = sys.argv[1]
    calendar = fetch(os.environ['LOGIN'], os.environ['GITHUB_TOKEN'])
    os.makedirs(os.path.dirname(output) or '.', exist_ok=True)
    with open(output, 'w', encoding='utf-8') as handle:
        handle.write(render(calendar))


if __name__ == '__main__':
    main()

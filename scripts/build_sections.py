"""README 본문 섹션 SVG(assets/{section,work,dive}-*-{dark,light}.svg)를 생성한다. 색상과 서체는 hero SVG와 같다.

    python3 scripts/build_sections.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": {"bg_top": "#0d1117", "bg_bottom": "#010409", "panel": "#0d1117", "glow": "rgba(63,185,80,.12)",
             "line": "#30363d", "ink": "#f0f6fc", "body": "#9da7b3", "muted": "#7d8590",
             "green": "#3fb950", "blue": "#79c0ff", "amber": "#d29922"},
    "light": {"bg_top": "#ffffff", "bg_bottom": "#f6f8fa", "panel": "#f6f8fa", "glow": "rgba(26,127,55,.08)",
              "line": "#d1d9e0", "ink": "#1f2328", "body": "#59636e", "muted": "#818c98",
              "green": "#1a7f37", "blue": "#0969da", "amber": "#9a6700"},
}

STYLE = """<style>
text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Apple SD Gothic Neo","Malgun Gothic",sans-serif}
.mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.line{opacity:0;animation:fade .45s ease forwards}
.d0{animation-delay:.25s}.d1{animation-delay:.9s}.d2{animation-delay:1.5s}.d3{animation-delay:2.1s}.d4{animation-delay:2.7s}.d5{animation-delay:3.3s}
@keyframes fade{to{opacity:1}}
.pulse{animation:pulse 1.9s ease infinite}@keyframes pulse{0%{opacity:1}50%{opacity:.35}100%{opacity:1}}
.flow{stroke-dasharray:5 7;animation:dash 1.1s linear infinite}@keyframes dash{to{stroke-dashoffset:-24}}
.cursor{animation:blink 1.05s steps(1) infinite}@keyframes blink{50%{opacity:0}}
@media (prefers-reduced-motion: reduce){*{animation:none!important}.line{opacity:1}}
</style>"""

PROJECTS = [
    {
        "slug": "ttoryeot", "no": "01", "title": "또렷", "status": "live", "tag": "local-first",
        "url": "qkrxodud.github.io/easy-read",
        "desc": "책갈피·형광펜·AI 요약 기록을 브라우저 로컬에 저장하는 Chrome 확장 프로그램. "
                "읽은 것이 사라지지 않게, 데이터는 기기 밖으로 나가지 않게.",
    },
    {
        "slug": "naeyong", "no": "02", "title": "내용", "status": "live", "tag": "privacy by design",
        "url": "naeyong.co.kr",
        "desc": "입력 내용을 서버로 전송하지 않고 내용증명·차용증·합의서·위임장·사직서를 완성하는 문서 작성 도구.",
    },
    {
        "slug": "btc", "no": "03", "title": "BTC 레이더", "status": "live", "tag": "daily data pipeline",
        "url": "btctiming.co.kr",
        "desc": "40개 이상의 시장 지표를 매일 수집·정규화해 0–100 종합 점수로 보여주는 대시보드. "
                "점수의 근거와 한계까지 함께 공개합니다.",
    },
    {
        "slug": "building", "no": "04", "title": "running · interview-connect", "status": "building",
        "tag": "work in progress", "url": "github.com/qkrxodud",
        "desc": "지금 만들고 있는 프로젝트. 완성되면 이 자리에 무엇을 해결하는지 정리해 둡니다.",
    },
]

DIVES = [
    {"slug": "kafka", "title": "Kafka 챌린지", "count": 16,
     "desc": "카프카가 왜 태어났는지부터 쓰면 좋은 경우와 쓰지 말아야 할 경우까지"},
    {"slug": "gc", "title": "GC 챌린지", "count": 15,
     "desc": "OS 기초부터 JVM 실행, 클래스 로딩, GC 내부 동작까지"},
    {"slug": "payment", "title": "결제 시스템 챌린지", "count": 12,
     "desc": "단일 서버 결제에서 멱등성, 동시성, Outbox·Saga, 대사까지 구조를 키워 가는 기록"},
    {"slug": "es", "title": "Elasticsearch 적용기", "count": 10,
     "desc": "대량 거래 데이터에서 RDBMS 인덱스의 한계를 만나 역인덱스로 넘어간 과정"},
    {"slug": "infra", "title": "인프라 흐름 공부", "count": 6,
     "desc": "Docker, Kafka, Kubernetes, Nginx, CI/CD를 요청과 데이터의 흐름으로 따라가기"},
    {"slug": "ai", "title": "AI로 개발하는 방식", "count": 3,
     "desc": "Claude로 개발하고 GPT로 리뷰하며, 세션을 나눠 역할을 주는 지금의 개발 방식"},
]

TOPICS = ["Spring 트랜잭션", "세션", "MySQL 인덱스", "격리 수준", "MVCC", "분산락", "데드락", "동시성"]

PRINCIPLES = [
    ("review", "개발은 Claude, 리뷰는 독립적인 모델인 GPT로 나눠 자기 결과물을 후하게 평가하지 않게 합니다."),
    ("parallel", "여러 에이전트 세션에 역할을 나눠 병렬로 진행하되, 파일 하나에는 편집자 하나만 둡니다."),
    ("verify", "화면은 직접 띄워 확인하고, 커밋과 push는 사람이 판단한 뒤에 남깁니다."),
    ("record", "설계 선택은 무엇을 비교했고 무엇을 포기했는지까지 기록합니다."),
]


def text_width(text, size):
    # 한글·전각 문자는 넓게, 영문·숫자·기호는 좁게 잡아 대략적인 폭을 계산한다
    return sum(size * (0.92 if ord(ch) > 0x2E80 else 0.56) for ch in text)


def wrap(text, size, max_width):
    lines, current = [], ""
    for word in text.split(" "):
        candidate = f"{current} {word}".strip()
        if text_width(candidate, size) <= max_width:
            current = candidate
            continue
        lines.append(current)
        current = word
    lines.append(current)
    return lines


def frame(c, width, height, label, body):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg_top"]}"/><stop offset="1" stop-color="{c["bg_bottom"]}"/></linearGradient>
<radialGradient id="glow" cx=".95" cy="0" r=".7"><stop offset="0" stop-color="{c["glow"]}"/><stop offset="1" stop-color="{c["glow"]}" stop-opacity="0"/></radialGradient>
{STYLE}
</defs>
<rect width="{width}" height="{height}" rx="16" fill="url(#bg)"/>
<rect width="{width}" height="{height}" rx="16" fill="url(#glow)"/>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="15" fill="none" stroke="{c["line"]}"/>
{body}
</svg>
"""


def paragraph(lines, x, y, size, line_height, fill):
    return "\n".join(
        f'<text x="{x}" y="{y + i * line_height}" font-size="{size}" fill="{fill}">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )


def section_header(c, no, title, subtitle):
    body = f"""<text x="40" y="52" class="mono" font-size="15" letter-spacing="3" fill="{c["green"]}">// {no}</text>
<text x="118" y="54" font-size="30" font-weight="800" letter-spacing="-.5" fill="{c["ink"]}">{escape(title)}</text>
<text x="40" y="92" font-size="18" fill="{c["body"]}">{escape(subtitle)}</text>
<line class="flow" x1="40" y1="118" x2="1160" y2="118" stroke="{c["green"]}" stroke-width="2" opacity=".45"/>"""
    return frame(c, 1200, 140, f"{title} — {subtitle}", body)


def project_card(c, project):
    width, height = 590, 300
    color = c["green"] if project["status"] == "live" else c["amber"]
    status = project["status"].upper()
    status_width = text_width(status, 13) + 38
    title_size = 30 if text_width(project["title"], 30) < width - 80 else 24
    desc = wrap(project["desc"], 17, width - 80)
    body = f"""<text x="40" y="54" class="mono" font-size="15" letter-spacing="3" fill="{c["muted"]}">{project["no"]}</text>
<rect x="{width - 40 - status_width}" y="34" width="{status_width}" height="28" rx="14" fill="none" stroke="{color}" stroke-opacity=".5"/>
<circle class="pulse" cx="{width - 40 - status_width + 16}" cy="48" r="5" fill="{color}"/>
<text x="{width - 40 - status_width + 28}" y="53" class="mono" font-size="13" letter-spacing="1" fill="{color}">{status}</text>
<text x="40" y="112" font-size="{title_size}" font-weight="800" letter-spacing="-.5" fill="{c["ink"]}">{escape(project["title"])}</text>
<text x="40" y="142" class="mono" font-size="14" fill="{c["blue"]}">{escape(project["tag"])}</text>
{paragraph(desc, 40, 184, 17, 27, c["body"])}
<line x1="40" y1="{height - 52}" x2="{width - 40}" y2="{height - 52}" stroke="{c["line"]}"/>
<text x="40" y="{height - 22}" class="mono" font-size="14" fill="{c["muted"]}"><tspan fill="{c["green"]}">→</tspan> {escape(project["url"])}</text>"""
    return frame(c, width, height, f'{project["title"]} — {project["desc"]}', body)


def dive_card(c, index, dive):
    width, height = 390, 250
    desc = wrap(dive["desc"], 16, width - 72)
    body = f"""<text x="32" y="48" class="mono" font-size="13" letter-spacing="2" fill="{c["green"]}">SERIES {index:02d}</text>
<text x="{width - 32}" y="58" text-anchor="end" font-size="40" font-weight="800" fill="{c["ink"]}">{dive["count"]}<tspan font-size="16" font-weight="500" fill="{c["muted"]}"> 편</tspan></text>
<text x="32" y="104" font-size="23" font-weight="800" letter-spacing="-.5" fill="{c["ink"]}">{escape(dive["title"])}</text>
{paragraph(desc, 32, 140, 16, 25, c["body"])}
<line class="flow" x1="32" y1="{height - 46}" x2="{width - 32}" y2="{height - 46}" stroke="{c["green"]}" stroke-width="2" opacity=".35"/>
<text x="32" y="{height - 18}" class="mono" font-size="13" fill="{c["muted"]}">read the series <tspan fill="{c["green"]}">→</tspan></text>"""
    return frame(c, width, height, f'{dive["title"]} {dive["count"]}편 — {dive["desc"]}', body)


def topics_card(c):
    width, height = 1200, 150
    chips, x = [], 40
    for topic in TOPICS:
        chip_width = text_width(topic, 17) + 36
        chips.append(f'<rect x="{x}" y="74" width="{chip_width}" height="40" rx="20" fill="{c["panel"]}" stroke="{c["line"]}"/>'
                     f'<text x="{x + 18}" y="100" font-size="17" fill="{c["body"]}">{escape(topic)}</text>')
        x += chip_width + 12
    body = f"""<text x="40" y="52" font-size="18" fill="{c["body"]}">그 밖에 실무에서 만난 사례 중심으로 정리하고 있는 주제들 <tspan class="mono" font-size="14" fill="{c["green"]}">→ 코징의 개발탐방</tspan></text>
{"".join(chips)}"""
    return frame(c, width, height, "그 밖의 주제: " + ", ".join(TOPICS), body)


def principles_window(c):
    width, height = 1200, 400
    rows = []
    for i, (key, sentence) in enumerate(PRINCIPLES):
        y = 168 + i * 50
        rows.append(f'<g class="line d{i + 1}"><text x="72" y="{y}" class="mono" font-size="15" fill="{c["green"]}">{i + 1:02d}</text>'
                    f'<text x="120" y="{y}" class="mono" font-size="15" fill="{c["blue"]}">{key}</text>'
                    f'<text x="230" y="{y}" font-size="18" fill="{c["body"]}">{escape(sentence)}</text></g>')
    prompt_y = 168 + len(PRINCIPLES) * 50
    body = f"""<circle cx="40" cy="36" r="6" fill="{c["line"]}"/><circle cx="62" cy="36" r="6" fill="{c["line"]}"/><circle cx="84" cy="36" r="6" fill="{c["line"]}"/>
<text x="110" y="42" class="mono" font-size="13" fill="{c["muted"]}">~/qkrxodud — how-i-work</text>
<line x1="0" y1="62" x2="{width}" y2="62" stroke="{c["line"]}"/>
<text class="line mono d0" x="40" y="112" font-size="17" fill="{c["ink"]}"><tspan fill="{c["green"]}">$</tspan> cat how-i-work.md</text>
{chr(10).join(rows)}
<g class="line d{len(PRINCIPLES) + 1}"><text x="40" y="{prompt_y}" class="mono" font-size="17" fill="{c["green"]}">$</text>
<rect class="cursor" x="62" y="{prompt_y - 16}" width="10" height="19" fill="{c["green"]}"/></g>"""
    return frame(c, width, height, "How I work: " + " ".join(s for _, s in PRINCIPLES), body)


def main():
    for theme, c in THEMES.items():
        write_theme(theme, c)


def write_theme(theme, c):
    files = {
        "section-work": section_header(c, "01", "SELECTED WORK", "만들고, 지금도 운영하고 있는 서비스들"),
        "section-dives": section_header(c, "02", "DEEP DIVES", "주제 하나를 잡으면 연재로 끝까지 파고듭니다"),
        "section-how": section_header(c, "03", "HOW I WORK", "겉으로 잘 안 보이는 동작을 테스트와 흐름도로 검증합니다"),
        "dive-topics": topics_card(c),
        "how-i-work": principles_window(c),
    }
    for project in PROJECTS:
        files[f'work-{project["slug"]}'] = project_card(c, project)
    for index, dive in enumerate(DIVES, start=1):
        files[f'dive-{dive["slug"]}'] = dive_card(c, index, dive)
    for name, content in files.items():
        (OUT / f"{name}-{theme}.svg").write_text(content, encoding="utf-8")
        print(f"wrote assets/{name}-{theme}.svg")

if __name__ == "__main__":
    main()

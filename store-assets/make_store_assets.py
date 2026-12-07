from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT = Path(r"C:\Users\myid9734\Documents\SafeView")
OUT = ROOT / "store-assets"
OUT.mkdir(parents=True, exist_ok=True)

FONT = r"C:\Windows\Fonts\malgun.ttf"
BOLD = r"C:\Windows\Fonts\malgunbd.ttf"

BLUE = "#0878F3"
BLUE_DARK = "#1764C8"
GREEN = "#35C66B"
GREEN_DARK = "#20A65A"
WHITE = "#FFFFFF"
INK = "#18324A"
PALE = "#F4F9FC"
LIGHT_BLUE = "#EAF4FF"


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else FONT, size)


def round_rectangle(draw, xy, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def draw_icon(draw, cx, cy, scale=1.0):
    s = scale
    green = GREEN
    white = WHITE
    blue = BLUE
    draw.rounded_rectangle(
        (cx - 92*s, cy - 92*s, cx + 92*s, cy + 92*s),
        radius=28*s,
        fill=white,
        outline="#DCE8F2",
        width=max(2, int(3*s))
    )
    points = [
        (cx - 38*s, cy + 18*s),
        (cx - 10*s, cy + 46*s),
        (cx + 52*s, cy - 26*s)
    ]
    draw.line(points, fill=blue, width=max(10, int(18*s)), joint="curve")
    draw.rectangle((cx - 44*s, cy - 58*s, cx + 44*s, cy + 8*s), fill=blue)
    draw.polygon([
        (cx - 44*s, cy - 58*s),
        (cx, cy - 92*s),
        (cx + 44*s, cy - 58*s)
    ], fill=white)
    draw.rectangle((cx - 58*s, cy - 48*s, cx - 44*s, cy + 48*s), fill=green)
    draw.rectangle((cx + 44*s, cy - 48*s, cx + 58*s, cy + 48*s), fill=green)


def create_feature_graphic():
    w, h = 1024, 500
    img = Image.new("RGB", (w, h), PALE)
    d = ImageDraw.Draw(img)

    d.ellipse((-160, -270, 430, 320), fill=LIGHT_BLUE)
    d.ellipse((790, 300, 1160, 670), fill="#DFF5E8")

    draw_icon(d, 190, 250, 1.18)

    title = "SafeScreen"
    subtitle = "초등학생 디지털 사용 습관을"
    subtitle2 = "안전하게 관리하세요"

    d.text((360, 100), title, font=font(58, True), fill=BLUE_DARK)
    d.text((360, 182), subtitle, font=font(34, True), fill=INK)
    d.text((360, 232), subtitle2, font=font(34, True), fill=INK)

    badges = ["앱 차단", "사용 시간", "스스로 관리"]
    x = 360
    for badge in badges:
        bb = d.textbbox((0, 0), badge, font=font(24, True))
        bw = bb[2] - bb[0] + 34
        round_rectangle(d, (x, 312, x+bw, 358), 23, WHITE, outline="#BDD8F2", width=2)
        d.text((x+17, 320), badge, font=font(24, True), fill=BLUE_DARK)
        x += bw + 14

    img.save(OUT / "feature_graphic_1024x500.png", quality=95)


def create_screenshot_caption(number, headline, subheadline, accent):
    w, h = 1080, 1920
    img = Image.new("RGB", (w, h), PALE)
    d = ImageDraw.Draw(img)

    d.rectangle((0, 0, w, 170), fill=WHITE)
    d.ellipse((760, -250, 1280, 270), fill=LIGHT_BLUE)
    d.ellipse((-220, 1460, 310, 1990), fill="#DCF4E5")

    d.text((90, 58), f"{number:02}", font=font(38, True), fill=accent)
    d.text((170, 60), "SafeScreen", font=font(38, True), fill=BLUE_DARK)

    d.text((90, 260), headline, font=font(48, True), fill=INK)

    sub_y = 352
    for line in subheadline:
        d.text((94, sub_y), line, font=font(34), fill=INK)
        sub_y += 52

    card_y = 610
    round_rectangle(d, (90, card_y, 990, 1740), 42, WHITE, outline="#CFE1EF", width=3)

    cx, cy = 540, 1040
    draw_icon(d, cx, cy, 2.35)

    feature_y = 1438
    round_rectangle(d, (170, feature_y, 910, feature_y+130), 32, LIGHT_BLUE)
    d.text((225, feature_y+34), "안전한 디지털 습관을 함께 만들어요", font=font(31, True), fill=BLUE_DARK)

    img.save(OUT / f"screenshot_{number:02}_caption.png", quality=95)


create_feature_graphic()
create_screenshot_caption(
    1,
    "유튜브와 카카오톡을 규칙적으로 관리하세요",
    ["유튜브와 카카오톡의 숏폼·오픈채팅을 차단합니다.", "보호자가 설정한 규칙을 일관되게 적용합니다."],
    GREEN_DARK
)
create_screenshot_caption(
    2,
    "보호자가 매일 사용할 시간을 지정하세요",
    ["허용 시간 타이머로 사용 시간을 관리합니다.", "시간이 끝나면 보호가 자동으로 시작됩니다."],
    BLUE_DARK
)
create_screenshot_caption(
    3,
    "보호자 PIN으로 설정을 안전하게 보호하세요",
    ["PIN 없이는 차단을 해제할 수 없습니다.", "기기 관리자와 함께 더 강하게 보호합니다."],
    GREEN_DARK
)
create_screenshot_caption(
    4,
    "카카오톡도 원하는 시간에만 허용하세요",
    ["사용 가능 시작·종료 시간을 설정합니다.", "자정이 넘어가는 시간대도 지원합니다."],
    BLUE_DARK
)
create_screenshot_caption(
    5,
    "차단 기록을 한눈에 확인하세요",
    ["앱 실행 차단 이력을 확인합니다.", "타이머와 차단 상태를 쉽게 관리합니다."],
    GREEN_DARK
)

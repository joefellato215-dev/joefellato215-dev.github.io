from pathlib import Path
from textwrap import wrap

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader


ROOT = Path(__file__).resolve().parent

OUTPUT = ROOT / "Joefel-Mal-ang-Lato-Resume.pdf"
PHOTO = ROOT / "profile-photo.jpg"

PAGE_W, PAGE_H = A4

# ---------------------------------------------------------
# Palette
# ---------------------------------------------------------

CREAM = colors.HexColor("#FFFFFF")
DARK = colors.HexColor("#071D3A")
ORANGE = colors.HexColor("#C99A3A")
TEXT = colors.HexColor("#172033")
MUTED = colors.HexColor("#667085")
WHITE = colors.HexColor("#FFFFFF")
SIDEBAR_TEXT = colors.HexColor("#FFFFFF")
SIDEBAR_MUTED = colors.HexColor("#D8DEE7")
RULE = colors.HexColor("#D9DEE7")

# ---------------------------------------------------------
# Layout
# ---------------------------------------------------------

LEFT = 40
RIGHT = 40
TOP = 34
BOTTOM = 34

HEADER_H = 145

BODY_TOP = PAGE_H - TOP - HEADER_H
BODY_BOTTOM = BOTTOM

CONTENT_W = PAGE_W - LEFT - RIGHT

MAIN_W = CONTENT_W * 0.55
SIDE_W = CONTENT_W - MAIN_W

MAIN_X = LEFT
SIDE_X = LEFT + MAIN_W

MAIN_PAD = 22
SIDE_PAD = 20

MAIN_TEXT_X = MAIN_X + MAIN_PAD
SIDE_TEXT_X = SIDE_X + SIDE_PAD

MAIN_TEXT_W = MAIN_W - (MAIN_PAD * 2)
SIDE_TEXT_W = SIDE_W - (SIDE_PAD * 2)


# ---------------------------------------------------------
# Text helpers
# ---------------------------------------------------------

def draw_text(c, text, x, y, font="Helvetica", size=9, color=TEXT):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawString(x, y, text)


def draw_right(c, text, x, y, font="Helvetica", size=9, color=TEXT):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawRightString(x, y, text)


def wrap_text(text, font, size, width):
    words = text.split()
    lines = []
    current = ""

    for word in words:
        candidate = word if not current else current + " " + word

        if stringWidth(candidate, font, size) <= width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word

    if current:
        lines.append(current)

    return lines


def paragraph(c, text, x, y, width, font="Helvetica", size=8.25,
              leading=10.8, color=TEXT):
    lines = wrap_text(text, font, size, width)

    c.setFont(font, size)
    c.setFillColor(color)

    for line in lines:
        c.drawString(x, y, line)
        y -= leading

    return y


def bullet(c, text, x, y, width, size=7.65, leading=9.6):
    bullet_x = x
    text_x = x + 9
    text_w = width - 9

    c.setFillColor(ORANGE)
    c.circle(bullet_x + 2.3, y + 2.2, 2.0, fill=1, stroke=0)

    lines = wrap_text(text, "Helvetica", size, text_w)

    c.setFillColor(TEXT)
    c.setFont("Helvetica", size)

    for i, line in enumerate(lines):
        c.drawString(text_x, y, line)
        y -= leading

    return y


def sidebar_paragraph(c, text, x, y, width, font="Helvetica",
                      size=8.0, leading=10.4, color=SIDEBAR_TEXT):
    return paragraph(
        c,
        text,
        x,
        y,
        width,
        font=font,
        size=size,
        leading=leading,
        color=color,
    )


def section_heading(c, title, x, y, width, dark=False):
    heading_color = SIDEBAR_TEXT if dark else TEXT

    c.setFont("Helvetica-Bold", 10.5)
    c.setFillColor(heading_color)
    c.drawString(x, y, title.upper())

    rule_y = y - 7

    c.setStrokeColor(ORANGE)
    c.setLineWidth(2)
    c.line(x, rule_y, x + min(42, width), rule_y)

    return rule_y - 17


# ---------------------------------------------------------
# Header
# ---------------------------------------------------------

def draw_header(c):
    header_y = PAGE_H - TOP - HEADER_H

    # Cream left header.
    c.setFillColor(CREAM)
    c.rect(0, header_y, MAIN_X + MAIN_W, HEADER_H, fill=1, stroke=0)

    # Dark right header.
    c.setFillColor(DARK)
    c.rect(SIDE_X, header_y, SIDE_W, HEADER_H, fill=1, stroke=0)

    # Name.
    name_x = MAIN_TEXT_X
    name_y = PAGE_H - TOP - 53

    c.setFillColor(TEXT)
    c.setFont("Helvetica-Bold", 24)
    c.drawString(name_x, name_y, "JOEFEL MAL-ANG")

    c.setFont("Helvetica-Bold", 24)
    c.drawString(name_x, name_y - 28, "LATO")

    c.setFillColor(ORANGE)
    c.setFont("Helvetica-Bold", 9.5)
    c.drawString(name_x, name_y - 52, "PROGRAMMER / WEB DEVELOPER")

    # Small orange rule under role.
    c.setStrokeColor(ORANGE)
    c.setLineWidth(2.2)
    c.line(name_x, name_y - 62, name_x + 58, name_y - 62)

    # Profile photo.
    if PHOTO.exists():
        photo_size = 94
        photo_x = SIDE_X + (SIDE_W - photo_size) / 2
        photo_y = header_y + (HEADER_H - photo_size) / 2 + 3

        try:
            c.saveState()

            path = c.beginPath()
            path.circle(
                photo_x + photo_size / 2,
                photo_y + photo_size / 2,
                photo_size / 2,
            )
            c.clipPath(path, stroke=0, fill=0)

            c.drawImage(
                ImageReader(str(PHOTO)),
                photo_x,
                photo_y,
                width=photo_size,
                height=photo_size,
                preserveAspectRatio=True,
                anchor="c",
                mask="auto",
            )

            c.restoreState()

            c.setStrokeColor(ORANGE)
            c.setLineWidth(2)
            c.circle(
                photo_x + photo_size / 2,
                photo_y + photo_size / 2,
                photo_size / 2 + 2,
                fill=0,
                stroke=1,
            )

        except Exception:
            pass


# ---------------------------------------------------------
# Main column
# ---------------------------------------------------------

def draw_main(c):
    # Shared body baseline keeps the main column visually aligned
    # with the sidebar while preserving the existing design.
    y = BODY_TOP - 22

    # Profile
    y = section_heading(c, "Profile", MAIN_TEXT_X, y, MAIN_TEXT_W)

    profile = (
        "Programmer and Web Developer focused on building practical, responsive, "
        "and user-focused websites and web applications. Experienced in "
        "developing modern interfaces and functional digital solutions, with a "
        "strong interest in continuous learning, problem-solving, and real-world "
        "technology."
    )

    y = paragraph(
        c,
        profile,
        MAIN_TEXT_X,
        y,
        MAIN_TEXT_W,
        size=8.15,
        leading=10.5,
    )

    y -= 8

    # Projects
    y = section_heading(
        c,
        "Projects & Practical Experience",
        MAIN_TEXT_X,
        y,
        MAIN_TEXT_W,
    )

    projects = [
        (
            "Prometheus Market",
            "E-commerce / Full-Stack Web Application",
            "Developed a modern e-commerce platform with product management, "
            "inventory intelligence, order management, customer features, "
            "analytics, and responsive web interfaces.",
            "HTML5, CSS3, JavaScript, Python, Flask, SQLite",
            [
                "Built responsive customer-facing commerce interfaces.",
                "Implemented inventory, order, customer, and analytics workflows.",
            ],
        ),
        (
            "Miguel Lechon",
            "Client Project • Business Website",
            "Developed a responsive client website for a local lechon business, "
            "presenting products, pricing, inquiries, and ordering through a "
            "professional digital experience.",
            "HTML5, CSS3, JavaScript, Responsive Web Design",
            [
                "Created a mobile-friendly layout for business content and services.",
                "Focused on clear presentation, usability, and responsive design.",
            ],
        ),
        (
            "Oculus AI",
            "AI Assistant / Python Project",
            "Developed an AI assistant project using Python with a focus on "
            "automation, voice interaction, tools, and intelligent workflows.",
            "Python, Flask, AI Tools, Automation",
            [
                "Developed Python-based assistant functionality and automation workflows.",
                "Explored voice interaction and tool-based intelligent workflows.",
            ],
        ),
        (
            "Personal Portfolio",
            "Responsive Web Development",
            "Designed and developed a responsive personal portfolio showcasing "
            "programming, web development, and project work.",
            "HTML5, CSS3, JavaScript, Responsive Web Design",
            [
                "Created a responsive portfolio to present technical projects and skills.",
                "Focused on clean navigation, presentation, and mobile usability.",
            ],
        ),
    ]

    for title, subtitle, description, technologies, bullets in projects:
        c.setFillColor(TEXT)
        c.setFont("Helvetica-Bold", 9.4)
        c.drawString(MAIN_TEXT_X, y, title)
        y -= 10

        c.setFillColor(MUTED)
        c.setFont("Helvetica-Bold", 7.25)
        y = paragraph(
            c,
            subtitle,
            MAIN_TEXT_X,
            y,
            MAIN_TEXT_W,
            font="Helvetica-Bold",
            size=7.25,
            leading=9,
            color=MUTED,
        )

        y -= 2

        y = paragraph(
            c,
            description,
            MAIN_TEXT_X,
            y,
            MAIN_TEXT_W,
            size=7.55,
            leading=9.3,
        )

        y -= 2

        y = paragraph(
            c,
            "Technologies: " + technologies,
            MAIN_TEXT_X,
            y,
            MAIN_TEXT_W,
            font="Helvetica-Bold",
            size=7.05,
            leading=8.6,
            color=MUTED,
        )

        y -= 2

        for item in bullets:
            y = bullet(
                c,
                item,
                MAIN_TEXT_X,
                y,
                MAIN_TEXT_W,
                size=7.25,
                leading=8.8,
            )

        y -= 5

    # Reference
    y = section_heading(c, "Reference", MAIN_TEXT_X, y, MAIN_TEXT_W)

    c.setFillColor(TEXT)
    c.setFont("Helvetica-Bold", 8.8)
    c.drawString(MAIN_TEXT_X, y, "Marlon C. Gacrama")
    y -= 11

    c.setFillColor(MUTED)
    c.setFont("Helvetica", 7.5)
    c.drawString(MAIN_TEXT_X, y, "Friend")
    y -= 10
    c.drawString(MAIN_TEXT_X, y, "marlonuno@gmail.com")
    y -= 10
    c.drawString(MAIN_TEXT_X, y, "(463) 838-6506")


# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------

def draw_sidebar(c):
    # Same top baseline as the main column for a cleaner vertical rhythm.
    y = BODY_TOP - 22

    # Contact
    y = section_heading(
        c,
        "Contact",
        SIDE_TEXT_X,
        y,
        SIDE_TEXT_W,
        dark=True,
    )

    contact = [
        ("EMAIL", "joefelato215@gmail.com"),
        ("PHONE", "09611041412"),
        ("LOCATION", "Cebu, Philippines"),
    ]

    for label, value in contact:
        c.setFillColor(ORANGE)
        c.setFont("Helvetica-Bold", 6.7)
        c.drawString(SIDE_TEXT_X, y, label)

        y -= 8

        y = sidebar_paragraph(
            c,
            value,
            SIDE_TEXT_X,
            y,
            SIDE_TEXT_W,
            size=7.8,
            leading=9.7,
        )

        y -= 7

    # Education
    y = section_heading(
        c,
        "Education",
        SIDE_TEXT_X,
        y,
        SIDE_TEXT_W,
        dark=True,
    )

    c.setFillColor(SIDEBAR_TEXT)
    c.setFont("Helvetica-Bold", 8.1)
    y = sidebar_paragraph(
        c,
        "Computer Engineering — Undergraduate",
        SIDE_TEXT_X,
        y,
        SIDE_TEXT_W,
        font="Helvetica-Bold",
        size=8.1,
        leading=10.2,
    )

    y -= 2

    y = sidebar_paragraph(
        c,
        "Colegio De San Antonio De Padua (CSAP)",
        SIDE_TEXT_X,
        y,
        SIDE_TEXT_W,
        size=7.8,
        leading=9.7,
    )

    y -= 2

    y = sidebar_paragraph(
        c,
        "Computer Engineering",
        SIDE_TEXT_X,
        y,
        SIDE_TEXT_W,
        size=7.6,
        leading=9.5,
    )

    y -= 2

    y = sidebar_paragraph(
        c,
        "Degree Not Completed",
        SIDE_TEXT_X,
        y,
        SIDE_TEXT_W,
        size=7.6,
        leading=9.5,
        color=SIDEBAR_MUTED,
    )

    y -= 8

    # Skills
    y = section_heading(
        c,
        "Skills",
        SIDE_TEXT_X,
        y,
        SIDE_TEXT_W,
        dark=True,
    )

    skills = [
        "HTML5",
        "CSS3",
        "JavaScript",
        "Python",
        "Flask",
        "Git",
        "GitHub",
        "Responsive Web Design",
        "UI/UX Design",
        "REST APIs",
        "SQLite",
    ]

    # Two compact skill columns.
    col_gap = 10
    col_w = (SIDE_TEXT_W - col_gap) / 2

    left_skills = skills[:6]
    right_skills = skills[6:]

    skill_y = y

    for skill in left_skills:
        c.setFillColor(ORANGE)
        c.circle(SIDE_TEXT_X + 2, skill_y + 2, 1.5, fill=1, stroke=0)

        c.setFillColor(SIDEBAR_TEXT)
        c.setFont("Helvetica", 7.35)
        c.drawString(SIDE_TEXT_X + 8, skill_y, skill)

        skill_y -= 12

    skill_y = y

    right_x = SIDE_TEXT_X + col_w + col_gap

    for skill in right_skills:
        c.setFillColor(ORANGE)
        c.circle(right_x + 2, skill_y + 2, 1.5, fill=1, stroke=0)

        c.setFillColor(SIDEBAR_TEXT)
        c.setFont("Helvetica", 7.35)
        c.drawString(right_x + 8, skill_y, skill)

        skill_y -= 13

    # CV-8.84A — return the actual bottom coordinate of
    # the lower/right skill column.
    return skill_y


# ---------------------------------------------------------
# Document
# ---------------------------------------------------------

def build_pdf():
    c = canvas.Canvas(str(OUTPUT), pagesize=A4)
    c.setTitle("Joefel Mal-Ang Lato — Resume")
    c.setAuthor("Joefel Mal-Ang Lato")

    # Base page.
    c.setFillColor(CREAM)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

    # Header.
    draw_header(c)

    # Main column.
    draw_main(c)

    # Full-height sidebar body.
    #
    # The dark sidebar is a structural column, not a content-sized
    # panel. Lock its bottom edge to BODY_BOTTOM so the dark column
    # always reaches the exact bottom of the CV body.
    c.setFillColor(DARK)

    sidebar_bg_bottom = BODY_BOTTOM
    sidebar_bg_height = BODY_TOP - BODY_BOTTOM

    c.rect(
        SIDE_X,
        sidebar_bg_bottom,
        SIDE_W,
        sidebar_bg_height,
        fill=1,
        stroke=0,
    )

    # Draw sidebar content over the full-height background.
    draw_sidebar(c)

    # Vertical divider.
    c.setStrokeColor(ORANGE)
    c.setLineWidth(0.8)
    c.line(SIDE_X, BODY_BOTTOM, SIDE_X, BODY_TOP)

    c.showPage()
    c.save()


if __name__ == "__main__":
    build_pdf()
    print(f"Generated: {OUTPUT}")

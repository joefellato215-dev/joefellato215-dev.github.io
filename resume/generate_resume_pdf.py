from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    KeepInFrame,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


# =========================================================
# FILES
# =========================================================

OUTPUT = "Joefel-Mal-ang-Lato-Resume.pdf"
PHOTO = Path("profile-photo.jpg")


# =========================================================
# PAGE
# =========================================================

PAGE_W, PAGE_H = A4

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    rightMargin=10 * mm,
    leftMargin=10 * mm,
    topMargin=9 * mm,
    bottomMargin=9 * mm,
)


# =========================================================
# PROFESSIONAL PALETTE
# =========================================================

INK = colors.HexColor("#25211e")
MUTED = colors.HexColor("#625b55")
SOFT = colors.HexColor("#8a8179")
PAPER = colors.HexColor("#fbfaf7")
PANEL = colors.HexColor("#eee9e1")
LINE = colors.HexColor("#d7cec3")
ACCENT = colors.HexColor("#80664f")
ACCENT_DARK = colors.HexColor("#604b39")
WHITE = colors.white


# =========================================================
# STYLES
# =========================================================

styles = getSampleStyleSheet()


NAME = ParagraphStyle(
    "CVName",
    parent=styles["Normal"],
    fontName="Times-Bold",
    fontSize=28,
    leading=29,
    textColor=INK,
    spaceAfter=2,
)

ROLE = ParagraphStyle(
    "CVRole",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=8.5,
    leading=10.5,
    textColor=ACCENT_DARK,
    spaceAfter=5,
)

CONTACT = ParagraphStyle(
    "CVContact",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=7.4,
    leading=9.5,
    textColor=MUTED,
)

SECTION = ParagraphStyle(
    "CVSection",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=8.2,
    leading=10,
    textColor=ACCENT_DARK,
    spaceBefore=0,
    spaceAfter=4,
)

BODY = ParagraphStyle(
    "CVBody",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=8.25,
    leading=11.2,
    textColor=MUTED,
    spaceAfter=4,
)

PROJECT_TITLE = ParagraphStyle(
    "CVProjectTitle",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=9.4,
    leading=11,
    textColor=INK,
    spaceAfter=1.5,
)

PROJECT_ROLE = ParagraphStyle(
    "CVProjectRole",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=7.2,
    leading=9,
    textColor=ACCENT_DARK,
    spaceAfter=2,
)

SIDEBAR_HEADING = ParagraphStyle(
    "CVSidebarHeading",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=7.8,
    leading=9.5,
    textColor=ACCENT_DARK,
    spaceAfter=4,
)

SIDEBAR_BODY = ParagraphStyle(
    "CVSidebarBody",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=7.15,
    leading=9.3,
    textColor=MUTED,
    spaceAfter=2,
)

SIDEBAR_BOLD = ParagraphStyle(
    "CVSidebarBold",
    parent=SIDEBAR_BODY,
    fontName="Helvetica-Bold",
    textColor=INK,
)

SMALL = ParagraphStyle(
    "CVSmall",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=6.8,
    leading=8.5,
    textColor=SOFT,
)


# =========================================================
# HELPERS
# =========================================================

def P(text, style=BODY):
    return Paragraph(text, style)


def horizontal_rule(width, color=LINE, thickness=0.35):
    return Table(
        [[""]],
        colWidths=[width],
        rowHeights=[thickness],
        style=TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), color),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]
        ),
    )


def section(title, width):
    return [
        Paragraph(title.upper(), SECTION),
        horizontal_rule(width),
        Spacer(1, 3),
    ]


def sidebar_section(title, width):
    return [
        Paragraph(title.upper(), SIDEBAR_HEADING),
        horizontal_rule(width, ACCENT, 0.55),
        Spacer(1, 3),
    ]


# =========================================================
# CONTENT WIDTHS
# =========================================================

CONTENT_W = PAGE_W - 20 * mm

SIDEBAR_W = 43 * mm
GAP_W = 6 * mm
MAIN_W = CONTENT_W - SIDEBAR_W - GAP_W


# =========================================================
# HEADER
# =========================================================

header_text = [
    Paragraph("JOEFEL MAL-ANG LATO", NAME),
    Paragraph("PROGRAMMER / WEB DEVELOPER", ROLE),
    Paragraph(
        "Cebu, Philippines &nbsp;&nbsp;•&nbsp;&nbsp; "
        "09610414212 &nbsp;&nbsp;•&nbsp;&nbsp; "
        "joefellato215@gmail.com",
        CONTACT,
    ),
]

photo_flowable = Spacer(1, 1)

if PHOTO.exists():
    try:
        photo_flowable = Image(
            str(PHOTO),
            width=27 * mm,
            height=27 * mm,
        )
        photo_flowable.hAlign = "RIGHT"
    except Exception:
        pass


header = Table(
    [[header_text, photo_flowable]],
    colWidths=[CONTENT_W - 31 * mm, 31 * mm],
    rowHeights=[30 * mm],
)

header.setStyle(
    TableStyle(
        [
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("ALIGN", (1, 0), (1, 0), "RIGHT"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ]
    )
)


# =========================================================
# MAIN COLUMN
# =========================================================

main = []


# ---------- PROFILE ----------

main.extend(section("Profile", MAIN_W))

profile = (
    "Programmer and Web Developer with a strong interest in building practical, "
    "responsive, and user-focused websites and web applications. Experienced in "
    "developing modern web interfaces, working with programming technologies, and "
    "turning ideas into functional digital solutions. Passionate about continuous "
    "learning, problem-solving, and using technology to create useful products and "
    "improve real-world processes."
)

main.append(P(profile))
main.append(Spacer(1, 5))


# ---------- PROJECTS ----------

main.extend(section("Projects & Practical Experience", MAIN_W))

projects = [
    (
        "Prometheus Market",
        "E-commerce / Full-Stack Web Application",
        "Developed a full-stack e-commerce platform with product management, "
        "inventory intelligence, order management, customer features, analytics, "
        "authentication, and responsive web interfaces using Python, Flask, "
        "JavaScript, SQLite, HTML5, and CSS3.",
    ),
    (
        "Miguel Lechon",
        "Client Project • Business Website / Web Application",
        "Designed and developed a responsive business website for Miguel Lechon, "
        "a local lechon business, as a client project. Built the website to present "
        "products and pricing clearly, improve customer inquiries and ordering, "
        "and provide a mobile-friendly experience across devices. Implemented "
        "frontend and backend functionality using HTML5, CSS3, JavaScript, "
        "Python, and Flask.",
    ),
    (
        "Oculus AI",
        "AI Assistant / Python Project",
        "Developed a Python-based AI assistant project focused on voice interaction, "
        "automation, and practical assistant functionality.",
    ),
    (
        "Personal Portfolio",
        "Responsive Web Development",
        "Built a responsive personal portfolio website to showcase projects, "
        "technical skills, and professional work.",
    ),
]


for title, subtitle, description in projects:
    project = [
        Paragraph(title, PROJECT_TITLE),
        Paragraph(subtitle, PROJECT_ROLE),
        Paragraph(description, BODY),
    ]

    project_table = Table(
        [["", project]],
        colWidths=[3 * mm, MAIN_W - 3 * mm],
    )

    project_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), LINE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (0, 0), 0),
                ("RIGHTPADDING", (0, 0), (0, 0), 4),
                ("LEFTPADDING", (1, 0), (1, 0), 8),
                ("RIGHTPADDING", (1, 0), (1, 0), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]
        )
    )

    main.append(project_table)
    main.append(Spacer(1, 5))


# ---------- EDUCATION ----------

main.extend(section("Education", MAIN_W))

main.extend(
    [
        Paragraph(
            "Colegio De San Antonio De Padua (CSAP)",
            PROJECT_TITLE,
        ),
        Paragraph(
            "Computer Engineering — Undergraduate",
            PROJECT_ROLE,
        ),
        Paragraph(
            "Degree Not Completed",
            SMALL,
        ),
    ]
)


# =========================================================
# SIDEBAR
# =========================================================

sidebar = []


# ---------- CONTACT ----------

sidebar.extend(sidebar_section("Contact", SIDEBAR_W))

sidebar.append(
    Paragraph(
        "<b>Cebu, Philippines</b><br/>"
        "09610414212<br/>"
        "joefellato215@gmail.com",
        SIDEBAR_BODY,
    )
)

sidebar.append(Spacer(1, 7))


# ---------- SKILLS ----------

sidebar.extend(sidebar_section("Skills", SIDEBAR_W))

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
    "Web Application Development",
]

for skill in skills:
    sidebar.append(
        Paragraph(
            "• " + skill,
            SIDEBAR_BODY,
        )
    )

sidebar.append(Spacer(1, 7))


# ---------- EDUCATION ----------

sidebar.extend(sidebar_section("Education", SIDEBAR_W))

sidebar.append(
    Paragraph(
        "<b>CSAP</b><br/>"
        "Computer Engineering<br/>"
        "Undergraduate<br/>"
        "Degree Not Completed",
        SIDEBAR_BODY,
    )
)

sidebar.append(Spacer(1, 7))


# ---------- REFERENCE ----------

sidebar.extend(sidebar_section("Reference", SIDEBAR_W))

sidebar.append(
    Paragraph(
        "<b>Marlon C. Gacrama</b><br/>"
        "Friend<br/>"
        "maruronu@gmail.com<br/>"
        "(+63) 939-681-0206",
        SIDEBAR_BODY,
    )
)


# =========================================================
# COLUMN FRAMES
# =========================================================

sidebar_frame = KeepInFrame(
    SIDEBAR_W,
    235 * mm,
    sidebar,
    mode="shrink",
)

main_frame = KeepInFrame(
    MAIN_W,
    235 * mm,
    main,
    mode="shrink",
)


body = Table(
    [["", sidebar_frame, "", main_frame]],
    colWidths=[0 * mm, SIDEBAR_W, GAP_W, MAIN_W],
    hAlign="LEFT",
)

body.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (1, 0), (1, 0), PANEL),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ]
    )
)


# =========================================================
# DOCUMENT
# =========================================================

story = [
    header,
    Spacer(1, 2),
    horizontal_rule(CONTENT_W, ACCENT, 0.8),
    Spacer(1, 6),
    body,
]


doc.build(story)

print("PDF generated successfully.")
print(f"Output: {OUTPUT}")
print(f"Photo used: {'YES' if PHOTO.exists() else 'NO'}")
print("Layout: professional two-column A4")
print("Content: preserved")

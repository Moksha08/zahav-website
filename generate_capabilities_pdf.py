from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, 
    ListFlowable, ListItem, Table, TableStyle, NextPageTemplate, PageBreak, Flowable, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
import os

# Fonts
font_dir = '/data/user/0/com.androidharness.app/files/linux/share/fonts/TTF'
pdfmetrics.registerFont(TTFont('DVS', os.path.join(font_dir,'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('DVS-B', os.path.join(font_dir,'DejaVuSans-Bold.ttf')))
pdfmetrics.registerFont(TTFont('DVS-O', os.path.join(font_dir,'DejaVuSans-Oblique.ttf')))
pdfmetrics.registerFont(TTFont('DVSerif', os.path.join(font_dir,'DejaVuSerif.ttf')))
pdfmetrics.registerFont(TTFont('DVSerif-B', os.path.join(font_dir,'DejaVuSerif-Bold.ttf')))
pdfmetrics.registerFont(TTFont('DVSerif-I', os.path.join(font_dir,'DejaVuSerif-Italic.ttf')))

# Colors
INK = colors.HexColor('#17130b')
INK2 = colors.HexColor('#2a2418')
MUTED = colors.HexColor('#5a5448')
GOLD = colors.HexColor('#b8892e')
GOLD_LIGHT = colors.HexColor('#d4a94f')
GOLD_PALE = colors.HexColor('#f6f0e0')
BG = colors.HexColor('#fbf8f2')
DARK = colors.HexColor('#0f0e0b')
DARK2 = colors.HexColor('#17130b')
WHITE = colors.HexColor('#f7f4ee')
RULE = colors.HexColor('#d8cdb5')

W, H = A4
M = 20*mm

styles = {
  'coverTag': ParagraphStyle('coverTag', fontName='DVS-B', fontSize=7.5, leading=10, textColor=GOLD_LIGHT, alignment=TA_LEFT, spaceBefore=4, spaceAfter=18, letterSpacing=2),
  'coverTitle': ParagraphStyle('coverTitle', fontName='DVSerif', fontSize=42, leading=48, textColor=WHITE, alignment=TA_LEFT, spaceAfter=6),
  'coverSub': ParagraphStyle('coverSub', fontName='DVSerif-I', fontSize=16, leading=22, textColor=colors.HexColor('#d8cdb5'), alignment=TA_LEFT, spaceAfter=18),
  'coverLine': ParagraphStyle('coverLine', fontName='DVS', fontSize=8.5, leading=13, textColor=colors.HexColor('#b8b0a0'), alignment=TA_LEFT, spaceBefore=2),
  'sectionKicker': ParagraphStyle('sectionKicker', fontName='DVS-B', fontSize=7.5, leading=10, textColor=GOLD, alignment=TA_LEFT, spaceBefore=2, spaceAfter=4, letterSpacing=2),
  'sectionTitle': ParagraphStyle('sectionTitle', fontName='DVSerif', fontSize=20, leading=24, textColor=INK, alignment=TA_LEFT, spaceAfter=6),
  'body': ParagraphStyle('body', fontName='DVS', fontSize=9, leading=14.5, textColor=INK2, alignment=TA_LEFT, spaceAfter=6),
  'bodyMuted': ParagraphStyle('bodyMuted', fontName='DVS', fontSize=8.8, leading=14, textColor=MUTED, alignment=TA_LEFT, spaceAfter=6),
  'capNum': ParagraphStyle('capNum', fontName='DVS-B', fontSize=6.8, leading=10, textColor=GOLD, letterSpacing=1.5, spaceBefore=0, spaceAfter=2),
  'capTitle': ParagraphStyle('capTitle', fontName='DVSerif-B', fontSize=12.5, leading=16, textColor=INK, spaceAfter=5),
  'bullet': ParagraphStyle('bullet', fontName='DVS', fontSize=8.4, leading=12.8, textColor=INK2, leftIndent=0),
  'small': ParagraphStyle('small', fontName='DVS', fontSize=7.5, leading=11, textColor=MUTED),
  'pullQuote': ParagraphStyle('pullQuote', fontName='DVSerif-I', fontSize=13.5, leading=20, textColor=INK, alignment=TA_LEFT, spaceBefore=4, spaceAfter=4),
  'approachTitle': ParagraphStyle('approachTitle', fontName='DVS-B', fontSize=9, leading=13, textColor=INK, spaceAfter=2),
  'approachBody': ParagraphStyle('approachBody', fontName='DVS', fontSize=8.2, leading=12.5, textColor=MUTED, spaceAfter=0),
  'contact': ParagraphStyle('contact', fontName='DVS', fontSize=9, leading=15, textColor=INK2, spaceAfter=2),
}

class GoldRule(Flowable):
    def __init__(self, width, color=GOLD_LIGHT, thickness=0.6, space=0):
        Flowable.__init__(self)
        self.width = width
        self.color = color
        self.thickness = thickness
        self.height = 6 + space
        self.space=space
    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        y = 3 + self.space/2
        self.canv.line(0, y, self.width, y)

class DarkBlock(Flowable):
    def __init__(self, width, height, fill=DARK):
        Flowable.__init__(self)
        self.width = width
        self.height = height
        self.fill = fill
    def draw(self):
        self.canv.setFillColor(self.fill)
        self.canv.rect(0,0,self.width,self.height,stroke=0,fill=1)

def cover_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(DARK)
    canvas.rect(0, 0, W, H, stroke=0, fill=1)
    # subtle top panel
    canvas.setFillColor(colors.HexColor('#14120e'))
    canvas.rect(0, H-105*mm, W, 105*mm, stroke=0, fill=1)
    # gold accent line
    canvas.setStrokeColor(GOLD_LIGHT)
    canvas.setLineWidth(0.8)
    canvas.line(M, H-36*mm, W-M, H-36*mm)
    # bottom line
    canvas.setStrokeColor(colors.HexColor('#3a3328'))
    canvas.setLineWidth(0.5)
    canvas.line(M, 28*mm, W-M, 28*mm)
    # small gold square accent
    canvas.setFillColor(GOLD_LIGHT)
    canvas.rect(M, H-46*mm, 8, 8, stroke=0, fill=1)
    # decorative right gold line
    canvas.setStrokeColor(colors.HexColor('#3a3328'))
    canvas.setLineWidth(0.4)
    canvas.line(W-M, 40*mm, W-M, H-50*mm)
    # footer
    canvas.setFillColor(colors.HexColor('#8a8275'))
    canvas.setFont('DVS', 7.5)
    canvas.drawString(M, 20*mm, 'zahav.us.ci')
    canvas.drawRightString(W-M, 20*mm, 'Capabilities & Services Profile  |  2026')
    # side text
    canvas.saveState()
    canvas.translate(W-M+5, 42*mm)
    canvas.rotate(90)
    canvas.setFillColor(colors.HexColor('#4a4338'))
    canvas.setFont('DVS', 6)
    canvas.drawString(0, 0, 'THE GOLD STANDARD OF WEB ENGINEERING')
    canvas.restoreState()
    # large faint ZAHAV watermark
    canvas.saveState()
    canvas.setFillColor(colors.HexColor('#1a1814'))
    canvas.setFont('DVSerif', 120)
    canvas.drawString(M-5, 55*mm, 'Z')
    canvas.restoreState()
    canvas.restoreState()

def content_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(BG)
    canvas.rect(0, 0, W, H, stroke=0, fill=1)
    # top rule
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(M, H-14*mm, W-M, H-14*mm)
    canvas.setFillColor(GOLD)
    canvas.setFont('DVS-B', 6.5)
    canvas.drawString(M, H-11*mm, 'ZAHAV')
    canvas.setFillColor(colors.HexColor('#8a8275'))
    canvas.setFont('DVS', 6.5)
    canvas.drawString(M+18*mm, H-11*mm, 'Capabilities & Services Profile')
    # bottom
    canvas.setStrokeColor(RULE)
    canvas.line(M, 14*mm, W-M, 14*mm)
    canvas.setFillColor(colors.HexColor('#8a8275'))
    canvas.setFont('DVS', 6.5)
    canvas.drawString(M, 10*mm, 'zahav.us.ci')
    canvas.drawCentredString(W/2, 10*mm, 'Confidential Business Profile')
    canvas.drawRightString(W-M, 10*mm, f'Page {doc.page}')
    canvas.restoreState()

def section_block(num, title, items):
    elems = []
    elems.append(Paragraph(f'0{num} / CAPABILITY' if num < 10 else f'{num} / CAPABILITY', styles['capNum']))
    elems.append(Paragraph(title, styles['capTitle']))
    bullet_items = []
    for it in items:
        bullet_items.append(ListItem(Paragraph(it, styles['bullet']), leftIndent=8))
    elems.append(ListFlowable(bullet_items, bulletType='bullet', leftIndent=6, bulletFontName='DVS', bulletFontSize=5, bulletColor=GOLD, bulletOffsetY=1, spaceBefore=0, spaceAfter=2, bulletDedent=6))
    return KeepTogether(elems)

def two_col_section(num, title, items, num2, title2, items2):
    # build two blocks as mini tables
    def block(n,t,its):
        b = []
        b.append(Paragraph(f'0{n} / CAPABILITY' if n < 10 else f'{n} / CAPABILITY', styles['capNum']))
        b.append(Paragraph(t, styles['capTitle']))
        bl = []
        for it in its:
            bl.append(ListItem(Paragraph(it, styles['bullet']), leftIndent=8))
        b.append(ListFlowable(bl, bulletType='bullet', leftIndent=6, bulletFontName='DVS', bulletFontSize=5, bulletColor=GOLD, bulletOffsetY=1, spaceBefore=0, spaceAfter=2, bulletDedent=6))
        return b
    left = block(num,title,items)
    right = block(num2,title2,items2)
    col_w = (W-2*M-10*mm)/2
    t = Table([[left, right]], colWidths=[col_w, col_w], style=TableStyle([
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('LEFTPADDING',(0,0),(-1,-1),0),
        ('RIGHTPADDING',(0,0),(0,0),10),
        ('RIGHTPADDING',(1,0),(1,0),0),
        ('TOPPADDING',(0,0),(-1,-1),0),
        ('BOTTOMPADDING',(0,0),(-1,-1),6),
    ]))
    return t

doc = BaseDocTemplate('/storage/emulated/0/Android/data/com.androidharness.app/files/workspace/Zahav-Capabilities-Profile.pdf',
    pagesize=A4, leftMargin=M, rightMargin=M, topMargin=22*mm, bottomMargin=22*mm)
cover_frame = Frame(M, 30*mm, W-2*M, H-78*mm, showBoundary=0)
body_frame = Frame(M, 20*mm, W-2*M, H-42*mm, showBoundary=0)
doc.addPageTemplates([
    PageTemplate(id='Cover', frames=[cover_frame], onPage=cover_page),
    PageTemplate(id='Body', frames=[body_frame], onPage=content_page),
])

story = []
# COVER
story.append(Paragraph('CAPABILITIES &amp; SERVICES PROFILE', styles['coverTag']))
story.append(Paragraph('ZAHAV', styles['coverTitle']))
story.append(Spacer(1, 2*mm))
story.append(GoldRule(60*mm, GOLD_LIGHT, 1))
story.append(Spacer(1, 6*mm))
story.append(Paragraph('The Gold Standard of Web Engineering.', styles['coverSub']))
story.append(Spacer(1, 6*mm))
story.append(Paragraph('A premium digital studio delivering thoughtfully designed, reliably engineered, and business-ready digital products for businesses that value quality.', ParagraphStyle('c2', parent=styles['coverLine'], fontSize=9.5, leading=15, textColor=colors.HexColor('#cfc8ba'), spaceAfter=10)))
story.append(Spacer(1, 12*mm))
story.append(Paragraph('<font color="#d4a94f" size="6">CORE EXPERTISE</font>', ParagraphStyle('c3', parent=styles['coverLine'], fontSize=6.5, leading=10, textColor=GOLD, spaceAfter=4, letterSpacing=1)))
story.append(Paragraph('Web Design &nbsp;·&nbsp; Full-Stack Development &nbsp;·&nbsp; E-Commerce &nbsp;·&nbsp; MLM Systems &nbsp;·&nbsp; CRM/ERP &nbsp;·&nbsp; AI &amp; Automation &nbsp;·&nbsp; Android Applications', ParagraphStyle('c3b', parent=styles['coverLine'], fontSize=8, leading=13, textColor=colors.HexColor('#b8b0a0'), spaceAfter=4)))
story.append(Spacer(1, 18*mm))
story.append(Paragraph('Led by John &amp; Mukti Emmanuel', ParagraphStyle('c4', parent=styles['coverLine'], fontSize=8.8, textColor=colors.HexColor('#d8cdb5'), spaceAfter=2)))
story.append(Paragraph('India-Based Web Development Studio', styles['coverLine']))

story.append(NextPageTemplate('Body'))
story.append(PageBreak())

# OVERVIEW
story.append(Paragraph('OVERVIEW', styles['sectionKicker']))
story.append(Paragraph('Built for businesses that value quality.', styles['sectionTitle']))
story.append(GoldRule(W-2*M, GOLD_LIGHT, 0.6))
story.append(Spacer(1, 4*mm))
story.append(Paragraph('Zahav designs and builds premium digital products for businesses that expect more than a generic online presence. From brand-focused websites to complex business systems, every project is approached with careful planning, refined design, reliable engineering, and long-term maintainability in mind.', styles['body']))
story.append(Paragraph('We combine strategy, design, and development to deliver solutions that are visually distinctive, functionally robust, and ready for real-world business use.', styles['bodyMuted']))
story.append(Spacer(1, 3*mm))

# CAPABILITIES
story.append(Paragraph('CAPABILITIES', styles['sectionKicker']))
story.append(Paragraph('Comprehensive digital services, delivered with precision.', styles['sectionTitle']))
story.append(GoldRule(W-2*M, GOLD_LIGHT, 0.6))
story.append(Spacer(1, 5*mm))

capabilities = [
    ("Website Design & UI/UX", [
        "Business websites, landing pages, portfolios, and SaaS platforms.",
        "Premium design direction inspired by Stripe, Linear, Notion, Vercel, and Apple.",
        "Multiple design concepts and mockups before final implementation.",
        "Responsive, mobile-first layouts across all devices.",
        "Light and dark themes with scalable, reusable design systems.",
        "Refined typography, color systems, spacing, and motion design.",
        "Modern UI components, dashboards, forms, and navigation systems.",
        "Custom logos, banners, icons, and SVG graphics.",
        "Website redesigns and visual experience enhancements.",
    ]),
    ("Frontend Web Development", [
        "HTML5, CSS3, JavaScript, and TypeScript development.",
        "Modern frameworks including React.js, Vite, and Next.js.",
        "Tailwind CSS and fully responsive interface development.",
        "Single-page and multi-page application development.",
        "Reusable component architecture built for scale.",
        "Interactive dashboards, forms, and custom widgets.",
        "API integration and dynamic content rendering.",
        "Performance optimization and search engine optimization (SEO).",
    ]),
    ("Backend & Full-Stack Development", [
        "Node.js, Express.js, and RESTful API development.",
        "Robust backend architecture, routing, and middleware.",
        "Secure authentication and role-based access control.",
        "CRUD operations and structured database integration.",
        "Admin panels and user-facing dashboards.",
        "Payment gateway integration and subscription systems.",
        "Secure database design and data protection practices.",
        "Email notifications, file uploads, and service integrations.",
        "End-to-end frontend and backend application delivery.",
    ]),
    ("Business Website Development", [
        "Corporate and professional business websites.",
        "Service-based and agency website solutions.",
        "High-conversion landing pages and lead-generation websites.",
        "Business portfolios and company profile websites.",
        "Contact forms and enquiry management workflows.",
        "SEO-friendly, mobile-responsive website delivery.",
        "Ongoing website maintenance and redesign services.",
    ]),
    ("E-Commerce Development", [
        "End-to-end online store development.",
        "Product catalogues and product management systems.",
        "Shopping cart and secure checkout experiences.",
        "Payment gateway integration.",
        "Inventory and order management.",
        "Customer accounts and order tracking.",
        "Admin dashboards and sales reporting.",
    ]),
    ("MLM Software Development", [
        "Binary, Matrix, and Unilevel MLM system development.",
        "Custom MLM compensation plan implementation.",
        "Member registration and referral management systems.",
        "Genealogy trees and network visualization.",
        "Automated commission calculation and distribution.",
        "E-wallet and withdrawal management.",
        "Member dashboards and administrative control panels.",
        "Transaction reports and payout management.",
    ]),
    ("CRM & ERP Development", [
        "Customer Relationship Management (CRM) systems.",
        "Enterprise Resource Planning (ERP) applications.",
        "Customer and employee management modules.",
        "Lead, sales, and task management workflows.",
        "Inventory and order management systems.",
        "Role-based dashboards and access permissions.",
        "Reporting, analytics, and business process automation.",
        "Custom business management solutions tailored to operations.",
    ]),
    ("Custom Software & Web Applications", [
        "Custom SaaS platforms and web application development.",
        "Business management systems and internal tools.",
        "Admin panels and analytics dashboards.",
        "Interactive tools, calculators, and utilities.",
        "Database-driven application development.",
        "Third-party API integrations and workflow automation.",
        "AI-powered application interfaces and integrations.",
        "Custom software built around specific business requirements.",
    ]),
    ("AI & Automation", [
        "AI-powered features for websites and applications.",
        "AI API integration and intelligent workflow design.",
        "Chatbots and intelligent virtual assistants.",
        "Python and Node.js automation solutions.",
        "Workflow automation and scheduled task execution.",
        "Data processing and automated report generation.",
        "API-based system integrations.",
        "Custom automation tools for business operations.",
    ]),
    ("Android App Development", [
        "Native Android development using Java and Kotlin.",
        "XML-based interfaces and Jetpack Compose UI.",
        "Android Studio and Gradle configuration.",
        "APK generation, signing, and installation support.",
        "API integration and local data storage.",
        "App debugging and crash resolution.",
        "Enhancements and feature additions for existing apps.",
    ]),
    ("Python, JavaScript & Bash Scripting", [
        "Python scripts and automation tools.",
        "JavaScript and Node.js utility development.",
        "Bash scripting and Linux command-line automation.",
        "Web scraping and API integrations.",
        "Excel, CSV, JSON, and PDF data processing.",
        "File management and batch processing workflows.",
        "Build scripts and development utilities.",
    ]),
    ("Existing Project Enhancement & Debugging", [
        "Codebase review, modification, and feature extension.",
        "Bug fixing and issue resolution across the stack.",
        "Frontend and backend debugging.",
        "Dependency and build error resolution.",
        "Code refactoring and performance optimization.",
        "Responsive design improvements.",
        "Performance and security enhancements.",
        "Application testing and ongoing maintenance.",
    ]),
    ("Testing, Deployment & Project Delivery", [
        "Cross-browser and mobile responsiveness testing.",
        "API and functional testing.",
        "Error diagnosis and console-level debugging.",
        "Build configuration and optimization.",
        "Server setup and deployment assistance.",
        "Complete source code handover with structured project files.",
        "Documentation and setup instructions.",
        "Ongoing maintenance and technical support.",
    ]),
]

# Render capabilities in two-column pairs
for i in range(0, len(capabilities), 2):
    n1, (t1, items1) = i+1, capabilities[i]
    if i+1 < len(capabilities):
        n2, (t2, items2) = i+2, capabilities[i+1]
        story.append(two_col_section(n1,t1,items1,n2,t2,items2))
    else:
        story.append(section_block(n1,t1,items1))
    story.append(Spacer(1, 2*mm))
    if i in (3, 7):  # gentle spacing breaks
        story.append(GoldRule(W-2*M, RULE, 0.4))
        story.append(Spacer(1, 2*mm))

story.append(Spacer(1, 2*mm))
story.append(GoldRule(W-2*M, GOLD_LIGHT, 0.6))
story.append(Spacer(1, 4*mm))

# Working Approach
story.append(Paragraph('WORKING APPROACH', styles['sectionKicker']))
story.append(Paragraph('A structured process from concept to delivery.', styles['sectionTitle']))
story.append(Spacer(1, 2*mm))

approach = [
    ("01", "Understand", "Define business objectives, requirements, and project scope with clarity."),
    ("02", "Plan", "Establish the right architecture, features, and technology stack."),
    ("03", "Design", "Develop 2–3 design directions and UI mockups for review."),
    ("04", "Develop", "Build the complete frontend, backend, and core functionality."),
    ("05", "Integrate", "Connect APIs, databases, payment systems, and third-party services."),
    ("06", "Test", "Validate performance, responsiveness, and functionality across devices."),
    ("07", "Refine", "Resolve issues and optimize for performance, stability, and security."),
    ("08", "Deliver", "Provide the complete working product with documentation and handover."),
]

# Approach as a table
rows = []
for idx in range(0, len(approach), 4):
    row = []
    for j in range(4):
        if idx+j < len(approach):
            num, title, desc = approach[idx+j]
            cell = [Paragraph(f'<font color="#b8892e">{num}</font>  <b>{title}</b>', styles['approachTitle']),
                    Paragraph(desc, styles['approachBody'])]
            row.append(cell)
        else:
            row.append([])
    rows.append(row)

col_w = (W-2*M) / 4
approach_table = Table(rows, colWidths=[col_w]*4, style=TableStyle([
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('LEFTPADDING',(0,0),(-1,-1),0),
    ('RIGHTPADDING',(0,0),(-1,-1),10),
    ('TOPPADDING',(0,0),(-1,-1),6),
    ('BOTTOMPADDING',(0,0),(-1,-1),8),
    ('LINEBELOW',(0,0),(-1,0),0.4, RULE),
]))
story.append(approach_table)
story.append(Spacer(1, 4*mm))

# Core Principle box
story.append(Spacer(1, 2*mm))
principle_inner = [
    [Paragraph('CORE PRINCIPLE', ParagraphStyle('cpk', parent=styles['sectionKicker'], textColor=GOLD_LIGHT, spaceBefore=0, spaceAfter=4)),],
    [Paragraph('More than design. Built to perform.', ParagraphStyle('cpt', parent=styles['sectionTitle'], fontSize=16, leading=21, textColor=WHITE, spaceAfter=6))],
    [Paragraph('Our focus goes beyond visual appeal. We build digital products that are professional, functional, responsive, secure, and maintainable—designed to support real business growth and long-term value.', ParagraphStyle('cpb', parent=styles['body'], textColor=colors.HexColor('#d8d1c4'), fontSize=9, leading=14.5, spaceAfter=0))],
]
pt = Table(principle_inner, colWidths=[W-2*M-16*mm], style=TableStyle([
    ('BACKGROUND',(0,0),(-1,-1),DARK),
    ('LEFTPADDING',(0,0),(-1,-1),14),
    ('RIGHTPADDING',(0,0),(-1,-1),14),
    ('TOPPADDING',(0,0),(0,0),14),
    ('BOTTOMPADDING',(0,-1),(-1,-1),14),
    ('TOPPADDING',(0,1),(-1,-1),2),
]))
story.append(pt)
story.append(Spacer(1, 6*mm))

# Closing / Contact
story.append(Paragraph('ENGAGEMENT', styles['sectionKicker']))
story.append(Paragraph('From concept to completion.', styles['sectionTitle']))
story.append(GoldRule(40*mm, GOLD_LIGHT, 0.6))
story.append(Spacer(1, 3*mm))
story.append(Paragraph('Whether you need a complete website, an e-commerce platform, MLM software, a CRM/ERP system, a SaaS product, a custom web application, or an Android app built from scratch, Zahav delivers end-to-end solutions. We also support existing projects with feature enhancements, debugging, automation, and ongoing maintenance.', styles['body']))
story.append(Spacer(1, 3*mm))
contact_data = [[
    Paragraph('<b>Website</b><br/><link href="https://zahav.us.ci" color="#b8892e">zahav.us.ci</link>', styles['contact']),
    Paragraph('<b>Studio</b><br/><font color="#5a5448">Zahav — India-Based Web Development Studio</font>', styles['contact']),
    Paragraph('<b>Leadership</b><br/><font color="#5a5448">John &amp; Mukti Emmanuel</font>', styles['contact']),
]]
ct = Table(contact_data, colWidths=[(W-2*M)/3]*3, style=TableStyle([
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('LINEABOVE',(0,0),(-1,0),0.5,RULE),
    ('TOPPADDING',(0,0),(-1,-1),10),
    ('LEFTPADDING',(0,0),(-1,-1),0),
    ('RIGHTPADDING',(0,0),(-1,-1),8),
]))
story.append(ct)

# Prepared by footer
story.append(Spacer(1, 6*mm))
story.append(GoldRule(W-2*M, GOLD_LIGHT, 0.6))
story.append(Spacer(1, 3*mm))
prepared = Table([[
    Paragraph('<b>COMPANY</b>', ParagraphStyle('cbc', parent=styles['small'], textColor=GOLD, spaceAfter=2, letterSpacing=1)),
    Paragraph('<b>TAGLINE</b>', ParagraphStyle('cbt', parent=styles['small'], textColor=GOLD, spaceAfter=2, letterSpacing=1)),
],[
    Paragraph('Zahav', ParagraphStyle('cbn', parent=styles['body'], fontSize=11, textColor=INK, spaceAfter=0)),
    Paragraph('The Gold Standard of Web Engineering', ParagraphStyle('cbt2', parent=styles['body'], fontSize=11, textColor=INK, spaceAfter=0)),
]], colWidths=[(W-2*M)/2]*2, style=TableStyle([
    ('LINEABOVE',(0,0),(-1,0),0.5,RULE),
    ('TOPPADDING',(0,0),(-1,-1),10),
    ('BOTTOMPADDING',(0,0),(-1,-1),8),
    ('LEFTPADDING',(0,0),(-1,-1),0),
    ('RIGHTPADDING',(0,0),(-1,-1),8),
]))
story.append(prepared)

doc.build(story)
print('ok')

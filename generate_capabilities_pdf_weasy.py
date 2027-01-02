from weasyprint import HTML, CSS
from pathlib import Path

html = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Zahav Capabilities Profile</title>
<style>
  @page { size: A4; margin: 18mm 16mm 18mm 16mm; background: #fbf8f2; }
  @page :first { margin: 0; background: #0f0e0b; }
  * { box-sizing: border-box; }
  body { margin:0; font-family: 'DejaVu Sans', 'Noto Sans', sans-serif; color:#1a1712; background:#fbf8f2; font-size:10.2pt; line-height:1.55; }
  .cover { width:210mm; min-height:297mm; background:#0f0e0b; color:#f5f1e8; padding:28mm 20mm 24mm 20mm; position:relative; }
  .cover .eyebrow { color:#d4a94f; font-size:8.5pt; letter-spacing:3px; font-weight:700; margin-bottom:18mm; text-transform:uppercase; }
  .cover h1 { font-family:'DejaVu Serif', Georgia, serif; font-size:54pt; margin:0 0 6mm 0; letter-spacing:2px; color:#f7f4ee; font-weight:400; }
  .cover .rule { width:60mm; height:2px; background:#d4a94f; margin:0 0 10mm 0; }
  .cover .tagline { font-family:'DejaVu Serif', Georgia, serif; font-size:18pt; color:#ddd5c4; margin:0 0 10mm 0; font-style:italic; }
  .cover .intro { font-size:10.5pt; color:#cfc8ba; line-height:1.75; max-width:150mm; margin:0 0 18mm 0; }
  .cover .label { color:#d4a94f; font-size:7.5pt; letter-spacing:2px; font-weight:700; margin-bottom:3mm; }
  .cover .expertise { font-size:9.5pt; color:#b8b0a0; line-height:1.8; max-width:150mm; margin-bottom:22mm; }
  .cover .by { font-size:9.5pt; color:#e2dacc; margin-bottom:2mm; }
  .cover .studio { font-size:9pt; color:#a8a096; }
  .cover .footer { position:absolute; left:20mm; right:20mm; bottom:18mm; display:flex; justify-content:space-between; font-size:8.5pt; color:#8a8275; border-top:1px solid #3a3328; padding-top:5mm; }
  .cover .footer a { color:#d4a94f; text-decoration:none; }
  .gold { color:#d4a94f; }

  .page { padding:0; }
  .topbar { display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #d8cdb5; padding-bottom:3mm; margin-bottom:8mm; font-size:7.5pt; }
  .topbar .brand { color:#b8892e; font-weight:700; letter-spacing:1px; }
  .topbar .name { color:#8a8275; }
  .section-kicker { color:#b8892e; font-size:8pt; font-weight:700; letter-spacing:2px; margin:0 0 2mm 0; text-transform:uppercase; }
  h2 { font-family:'DejaVu Serif', Georgia, serif; font-size:22pt; font-weight:400; color:#17130b; margin:0 0 4mm 0; line-height:1.2; }
  .gold-rule { height:1px; background:#d4a94f; margin:0 0 5mm 0; border:0; }
  .light-rule { height:1px; background:#d8cdb5; margin:4mm 0; border:0; }
  p { margin:0 0 4mm 0; color:#2a2418; font-size:10pt; line-height:1.7; }
  p.muted { color:#5a5448; }

  .caps-grid { display:block; }
  .cap-row { display:flex; gap:10mm; margin-bottom:6mm; page-break-inside: avoid; break-inside: avoid; }
  .cap { flex:1; min-width:0; }
  .cap-num { color:#b8892e; font-size:7.5pt; font-weight:700; letter-spacing:1.5px; margin-bottom:1.5mm; }
  .cap h3 { font-family:'DejaVu Serif', Georgia, serif; font-size:13.5pt; color:#17130b; margin:0 0 3mm 0; font-weight:700; line-height:1.25; }
  .cap ul { margin:0; padding-left:4.5mm; }
  .cap li { margin:0 0 2mm 0; color:#2a2418; font-size:10pt; line-height:1.6; padding-left:1.5mm; }
  .cap li::marker { color:#d4a94f; font-size:8pt; }

  .approach { display:flex; gap:6mm; margin-top:4mm; }
  .approach-col { flex:1; }
  .step { margin-bottom:5mm; page-break-inside: avoid; }
  .step .n { color:#b8892e; font-weight:700; font-size:9pt; margin-right:2mm; }
  .step .t { font-weight:700; color:#17130b; font-size:10pt; }
  .step .d { color:#5a5448; font-size:9.5pt; line-height:1.65; margin-top:1mm; }

  .principle { background:#0f0e0b; color:#f5f1e8; padding:8mm 8mm; margin:6mm 0; page-break-inside: avoid; }
  .principle .kicker { color:#d4a94f; font-size:8pt; font-weight:700; letter-spacing:2px; margin-bottom:2mm; }
  .principle h3 { font-family:'DejaVu Serif', Georgia, serif; font-size:17pt; margin:0 0 3mm 0; font-weight:400; color:#f7f4ee; }
  .principle p { color:#d8d1c4; margin:0; font-size:10pt; line-height:1.75; }

  .contact { display:flex; gap:8mm; margin-top:5mm; border-top:1px solid #d8cdb5; padding-top:5mm; page-break-inside: avoid; }
  .contact > div { flex:1; }
  .contact .lbl { font-weight:700; font-size:9pt; color:#17130b; margin-bottom:1mm; }
  .contact .val { font-size:9.5pt; color:#5a5448; }
  .contact a { color:#b8892e; text-decoration:none; }

  .prepared { display:flex; gap:8mm; margin-top:8mm; border-top:1px solid #d4a94f; padding-top:5mm; page-break-inside: avoid; }
  .prepared > div { flex:1; }
  .prepared .lbl { font-weight:700; font-size:8pt; color:#b8892e; letter-spacing:1px; margin-bottom:1.5mm; }
  .prepared .val { font-size:12pt; color:#17130b; }

  .page-footer { position: fixed; bottom: -10mm; left:0; right:0; font-size:7.5pt; color:#8a8275; display:flex; justify-content:space-between; border-top:1px solid #d8cdb5; padding-top:2mm; }
  .page-footer a { color:#8a8275; text-decoration:none; }
</style>
</head>
<body>
  <div class="cover">
    <div class="eyebrow">Capabilities &amp; Services Profile</div>
    <h1>ZAHAV</h1>
    <div class="rule"></div>
    <div class="tagline">The Gold Standard of Web Engineering.</div>
    <div class="intro">A premium digital studio delivering thoughtfully designed, reliably engineered, and business-ready digital products for businesses that value quality.</div>
    <div class="label">CORE EXPERTISE</div>
    <div class="expertise">Web Design &nbsp;·&nbsp; Full-Stack Development &nbsp;·&nbsp; E-Commerce &nbsp;·&nbsp; MLM Systems &nbsp;·&nbsp; CRM/ERP &nbsp;·&nbsp; AI &amp; Automation &nbsp;·&nbsp; Android Applications</div>
    <div class="by">Led by John &amp; Mukti Emmanuel</div>
    <div class="studio">India-Based Web Development Studio</div>
    <div class="footer">
      <div><a href="https://zahav.us.ci">zahav.us.ci</a></div>
      <div>Capabilities &amp; Services Profile  |  2026</div>
    </div>
  </div>

  <div class="page">
    <div class="topbar"><span class="brand">ZAHAV</span><span class="name">Capabilities &amp; Services Profile</span></div>

    <div class="section-kicker">Overview</div>
    <h2>Built for businesses that value quality.</h2>
    <hr class="gold-rule">
    <p>Zahav designs and builds premium digital products for businesses that expect more than a generic online presence. From brand-focused websites to complex business systems, every project is approached with careful planning, refined design, reliable engineering, and long-term maintainability in mind.</p>
    <p class="muted">We combine strategy, design, and development to deliver solutions that are visually distinctive, functionally robust, and ready for real-world business use.</p>

    <div class="section-kicker" style="margin-top:8mm;">Capabilities</div>
    <h2>Comprehensive digital services, delivered with precision.</h2>
    <hr class="gold-rule">

    <div class="caps-grid">
      <div class="cap-row">
        <div class="cap">
          <div class="cap-num">01 / CAPABILITY</div>
          <h3>Website Design &amp; UI/UX</h3>
          <ul>
            <li>Business websites, landing pages, portfolios, and SaaS platforms</li>
            <li>Premium design direction inspired by Stripe, Linear, Notion, Vercel, and Apple</li>
            <li>Multiple design concepts and mockups before final implementation</li>
            <li>Responsive, mobile-first layouts across all devices</li>
            <li>Light and dark themes with scalable, reusable design systems</li>
            <li>Refined typography, color systems, spacing, and motion design</li>
            <li>Modern UI components, dashboards, forms, and navigation systems</li>
            <li>Custom logos, banners, icons, and SVG graphics</li>
            <li>Website redesigns and visual experience enhancements</li>
          </ul>
        </div>
        <div class="cap">
          <div class="cap-num">02 / CAPABILITY</div>
          <h3>Frontend Web Development</h3>
          <ul>
            <li>HTML5, CSS3, JavaScript, and TypeScript development</li>
            <li>Modern frameworks including React.js, Vite, and Next.js</li>
            <li>Tailwind CSS and fully responsive interface development</li>
            <li>Single-page and multi-page application development</li>
            <li>Reusable component architecture built for scale</li>
            <li>Interactive dashboards, forms, and custom widgets</li>
            <li>API integration and dynamic content rendering</li>
            <li>Performance optimization and search engine optimization (SEO)</li>
          </ul>
        </div>
      </div>

      <div class="cap-row">
        <div class="cap">
          <div class="cap-num">03 / CAPABILITY</div>
          <h3>Backend &amp; Full-Stack Development</h3>
          <ul>
            <li>Node.js, Express.js, and RESTful API development</li>
            <li>Robust backend architecture, routing, and middleware</li>
            <li>Secure authentication and role-based access control</li>
            <li>CRUD operations and structured database integration</li>
            <li>Admin panels and user-facing dashboards</li>
            <li>Payment gateway integration and subscription systems</li>
            <li>Secure database design and data protection practices</li>
            <li>Email notifications, file uploads, and service integrations</li>
            <li>End-to-end frontend and backend application delivery</li>
          </ul>
        </div>
        <div class="cap">
          <div class="cap-num">04 / CAPABILITY</div>
          <h3>Business Website Development</h3>
          <ul>
            <li>Corporate and professional business websites</li>
            <li>Service-based and agency website solutions</li>
            <li>High-conversion landing pages and lead-generation websites</li>
            <li>Business portfolios and company profile websites</li>
            <li>Contact forms and enquiry management workflows</li>
            <li>SEO-friendly, mobile-responsive website delivery</li>
            <li>Ongoing website maintenance and redesign services</li>
          </ul>
        </div>
      </div>

      <div class="cap-row">
        <div class="cap">
          <div class="cap-num">05 / CAPABILITY</div>
          <h3>E-Commerce Development</h3>
          <ul>
            <li>End-to-end online store development</li>
            <li>Product catalogues and product management systems</li>
            <li>Shopping cart and secure checkout experiences</li>
            <li>Payment gateway integration</li>
            <li>Inventory and order management</li>
            <li>Customer accounts and order tracking</li>
            <li>Admin dashboards and sales reporting</li>
          </ul>
        </div>
        <div class="cap">
          <div class="cap-num">06 / CAPABILITY</div>
          <h3>MLM Software Development</h3>
          <ul>
            <li>Binary, Matrix, and Unilevel MLM system development</li>
            <li>Custom MLM compensation plan implementation</li>
            <li>Member registration and referral management systems</li>
            <li>Genealogy trees and network visualization</li>
            <li>Automated commission calculation and distribution</li>
            <li>E-wallet and withdrawal management</li>
            <li>Member dashboards and administrative control panels</li>
            <li>Transaction reports and payout management</li>
          </ul>
        </div>
      </div>

      <div class="cap-row">
        <div class="cap">
          <div class="cap-num">07 / CAPABILITY</div>
          <h3>CRM &amp; ERP Development</h3>
          <ul>
            <li>Customer Relationship Management (CRM) systems</li>
            <li>Enterprise Resource Planning (ERP) applications</li>
            <li>Customer and employee management modules</li>
            <li>Lead, sales, and task management workflows</li>
            <li>Inventory and order management systems</li>
            <li>Role-based dashboards and access permissions</li>
            <li>Reporting, analytics, and business process automation</li>
            <li>Custom business management solutions tailored to operations</li>
          </ul>
        </div>
        <div class="cap">
          <div class="cap-num">08 / CAPABILITY</div>
          <h3>Custom Software &amp; Web Applications</h3>
          <ul>
            <li>Custom SaaS platforms and web application development</li>
            <li>Business management systems and internal tools</li>
            <li>Admin panels and analytics dashboards</li>
            <li>Interactive tools, calculators, and utilities</li>
            <li>Database-driven application development</li>
            <li>Third-party API integrations and workflow automation</li>
            <li>AI-powered application interfaces and integrations</li>
            <li>Custom software built around specific business requirements</li>
          </ul>
        </div>
      </div>

      <div class="cap-row">
        <div class="cap">
          <div class="cap-num">09 / CAPABILITY</div>
          <h3>AI &amp; Automation</h3>
          <ul>
            <li>AI-powered features for websites and applications</li>
            <li>AI API integration and intelligent workflow design</li>
            <li>Chatbots and intelligent virtual assistants</li>
            <li>Python and Node.js automation solutions</li>
            <li>Workflow automation and scheduled task execution</li>
            <li>Data processing and automated report generation</li>
            <li>API-based system integrations</li>
            <li>Custom automation tools for business operations</li>
          </ul>
        </div>
        <div class="cap">
          <div class="cap-num">10 / CAPABILITY</div>
          <h3>Android App Development</h3>
          <ul>
            <li>Native Android development using Java and Kotlin</li>
            <li>XML-based interfaces and Jetpack Compose UI</li>
            <li>Android Studio and Gradle configuration</li>
            <li>APK generation, signing, and installation support</li>
            <li>API integration and local data storage</li>
            <li>App debugging and crash resolution</li>
            <li>Enhancements and feature additions for existing apps</li>
          </ul>
        </div>
      </div>

      <div class="cap-row">
        <div class="cap">
          <div class="cap-num">11 / CAPABILITY</div>
          <h3>Python, JavaScript &amp; Bash Scripting</h3>
          <ul>
            <li>Python scripts and automation tools</li>
            <li>JavaScript and Node.js utility development</li>
            <li>Bash scripting and Linux command-line automation</li>
            <li>Web scraping and API integrations</li>
            <li>Excel, CSV, JSON, and PDF data processing</li>
            <li>File management and batch processing workflows</li>
            <li>Build scripts and development utilities</li>
          </ul>
        </div>
        <div class="cap">
          <div class="cap-num">12 / CAPABILITY</div>
          <h3>Existing Project Enhancement &amp; Debugging</h3>
          <ul>
            <li>Codebase review, modification, and feature extension</li>
            <li>Bug fixing and issue resolution across the stack</li>
            <li>Frontend and backend debugging</li>
            <li>Dependency and build error resolution</li>
            <li>Code refactoring and performance optimization</li>
            <li>Responsive design improvements</li>
            <li>Performance and security enhancements</li>
            <li>Application testing and ongoing maintenance</li>
          </ul>
        </div>
      </div>

      <div class="cap-row">
        <div class="cap">
          <div class="cap-num">13 / CAPABILITY</div>
          <h3>Testing, Deployment &amp; Project Delivery</h3>
          <ul>
            <li>Cross-browser and mobile responsiveness testing</li>
            <li>API and functional testing</li>
            <li>Error diagnosis and console-level debugging</li>
            <li>Build configuration and optimization</li>
            <li>Server setup and deployment assistance</li>
            <li>Complete source code handover with structured project files</li>
            <li>Documentation and setup instructions</li>
            <li>Ongoing maintenance and technical support</li>
          </ul>
        </div>
        <div class="cap"></div>
      </div>
    </div>

    <hr class="light-rule">
    <div class="section-kicker">Working Approach</div>
    <h2>A structured process from concept to delivery.</h2>
    <div class="approach">
      <div class="approach-col">
        <div class="step"><div><span class="n">01</span><span class="t">Understand</span></div><div class="d">Define business objectives, requirements, and project scope with clarity</div></div>
        <div class="step"><div><span class="n">02</span><span class="t">Plan</span></div><div class="d">Establish the right architecture, features, and technology stack</div></div>
      </div>
      <div class="approach-col">
        <div class="step"><div><span class="n">03</span><span class="t">Design</span></div><div class="d">Develop 2–3 design directions and UI mockups for review</div></div>
        <div class="step"><div><span class="n">04</span><span class="t">Develop</span></div><div class="d">Build the complete frontend, backend, and core functionality</div></div>
      </div>
      <div class="approach-col">
        <div class="step"><div><span class="n">05</span><span class="t">Integrate</span></div><div class="d">Connect APIs, databases, payment systems, and third-party services</div></div>
        <div class="step"><div><span class="n">06</span><span class="t">Test</span></div><div class="d">Validate performance, responsiveness, and functionality across devices</div></div>
      </div>
      <div class="approach-col">
        <div class="step"><div><span class="n">07</span><span class="t">Refine</span></div><div class="d">Resolve issues and optimize for performance, stability, and security</div></div>
        <div class="step"><div><span class="n">08</span><span class="t">Deliver</span></div><div class="d">Provide the complete working product with documentation and handover</div></div>
      </div>
    </div>

    <div class="principle">
      <div class="kicker">CORE PRINCIPLE</div>
      <h3>More than design. Built to perform.</h3>
      <p>Our focus goes beyond visual appeal. We build digital products that are professional, functional, responsive, secure, and maintainable—designed to support real business growth and long-term value.</p>
    </div>

    <div class="section-kicker">Engagement</div>
    <h2>From concept to completion.</h2>
    <hr class="gold-rule" style="width:40mm;">
    <p>Whether you need a complete website, an e-commerce platform, MLM software, a CRM/ERP system, a SaaS product, a custom web application, or an Android app built from scratch, Zahav delivers end-to-end solutions. We also support existing projects with feature enhancements, debugging, automation, and ongoing maintenance.</p>

    <div class="contact">
      <div><div class="lbl">Website</div><div class="val"><a href="https://zahav.us.ci">zahav.us.ci</a></div></div>
      <div><div class="lbl">Studio</div><div class="val">Zahav — India-Based Web Development Studio</div></div>
      <div><div class="lbl">Leadership</div><div class="val">John &amp; Mukti Emmanuel</div></div>
    </div>

    <div class="prepared">
      <div><div class="lbl">PREPARED BY</div><div class="val">Dennis</div></div>
      <div><div class="lbl">COMPANY</div><div class="val">Zahav</div></div>
      <div><div class="lbl">TAGLINE</div><div class="val">The Gold Standard of Web Engineering</div></div>
    </div>
  </div>
</body>
</html>
"""

out = '/storage/emulated/0/Android/data/com.androidharness.app/files/workspace/Zahav-Capabilities-Profile.pdf'
HTML(string=html, base_url=str(Path(out).parent)).write_pdf(out)
print('ok')

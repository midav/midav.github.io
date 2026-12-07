import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas


class NumberedCanvas(canvas.Canvas):
    """Canvas that performs a two-pass render to display 'Page X of Y' on all pages."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            super().showPage()
        super().save()

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor('#718096'))
        # Left footer: Document info
        self.drawString(36, 20, "Vadym Zakrynychnyi — Curriculum Vitae")
        # Right footer: Page numbers
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(letter[0] - 36, 20, page_text)
        self.restoreState()



def create_pdf(filename="Vadym_Zakrynychnyi_CV.pdf"):
    # 0.5 inch margins to ensure clean structure and fit well
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=36, rightMargin=36,
        topMargin=36, bottomMargin=36
    )

    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=colors.HexColor('#1A365D'),
        spaceAfter=4
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=14,
        textColor=colors.HexColor('#4A5568'),
        spaceAfter=6
    )

    contact_style = ParagraphStyle(
        'ContactInfo',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#2D3748'),
        spaceAfter=12
    )

    h1_style = ParagraphStyle(
        'SectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=colors.HexColor('#1A365D'),
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=13.5,
        textColor=colors.HexColor('#2D3748'),
        spaceAfter=6
    )

    job_title_style = ParagraphStyle(
        'JobTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=colors.HexColor('#2C5282'),
        spaceBefore=5,
        spaceAfter=2,
        keepWithNext=True
    )

    bullet_style = ParagraphStyle(
        'BulletCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13,
        textColor=colors.HexColor('#2D3748'),
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=3
    )

    story = []

    # Header Section
    story.append(Paragraph("Vadym Zakrynychnyi", title_style))
    story.append(Paragraph(
        "Senior Site Reliability Engineer | Platform Engineer | Cloud Infrastructure Engineer", subtitle_style))
    story.append(Paragraph(
        '<a href="mailto:vadym.zakrynychnyi@gmail.com" color="#2C5282">vadym.zakrynychnyi@gmail.com</a>  •  '
        '<a href="https://linkedin.com/in/vadym-zakrynychnyi" color="#2C5282">linkedin.com/in/vadym-zakrynychnyi</a>',
        contact_style
    ))

    def add_section_header(title):
        story.append(Paragraph(title, h1_style))
        story.append(HRFlowable(width="100%", thickness=1,
                     color=colors.HexColor('#CBD5E0'), spaceAfter=8))

    # Professional Summary
    add_section_header("PROFESSIONAL SUMMARY")
    summary_text = ("Senior Site Reliability Engineer with 15+ years of experience designing, automating, and operating "
                    "large-scale Linux infrastructure across AWS and Google Cloud Platform. Expert in Infrastructure as Code, "
                    "Nomad, Linux, Terraform, cloud networking, observability, and production operations. Experienced in building "
                    "reliable, scalable, and secure platforms through automation and engineering best practices. Passionate about "
                    "improving platform reliability, operational excellence, and developer productivity by applying Site Reliability Engineering principles.")
    story.append(Paragraph(summary_text, body_style))

    # Technical Expertise
    add_section_header("TECHNICAL EXPERTISE")
    expertise = [
        "<b>Cloud:</b> AWS, Google Cloud Platform (GCP)",
        "<b>Containers & Orchestration:</b> Nomad, Docker, Kubernetes, Vagrant",
        "<b>Infrastructure as Code:</b> Terraform, Puppet, Ansible, Chef",
        "<b>CI/CD & Automation:</b> Jenkins, Git, Go, Python, Bash",
        "<b>Monitoring & Observability:</b> Prometheus, Grafana, ELK, Nagios, Zabbix, Zenoss",
        "<b>Databases:</b> MySQL, PostgreSQL, Percona Server, Redis, MongoDB, HBase",
        "<b>Networking:</b> DNS, BGP, VPN, NAT, Firewalls, Load Balancing, LDAP",
        "<b>Operating Systems:</b> Linux, Cisco IOS"
    ]
    for exp in expertise:
        story.append(Paragraph(f"• {exp}", bullet_style))

    # Professional Experience
    add_section_header("PROFESSIONAL EXPERIENCE")

    # BigCommerce
    story.append(Paragraph(
        "<b>Senior Infrastructure Engineer</b> — BigCommerce | Kyiv, Ukraine (2019 – 2024)", job_title_style))
    story.append(Paragraph(
        "<i>Environment: AWS • GCP • Nomad • Terraform • Puppet • Prometheus • Grafana • Go • Python</i>", body_style))
    bc_bullets = [
        "Designed, provisioned, and maintained cloud infrastructure components across AWS and Google Cloud Platform using Terraform and Puppet.",
        "Administered and optimized Linux production systems across cloud and on-premises environments.",
        "Built reusable Terraform modules to standardize infrastructure provisioning and configuration management.",
        "Automated infrastructure provisioning and operational workflows using Terraform, Puppet, Go, Python, and Bash.",
        "Built and maintained monitoring and observability solutions using Prometheus and Grafana to improve production visibility and incident response.",
        "Participated in a 24×7 on-call rotation, diagnosing and resolving complex production incidents while maintaining service reliability.",
        "Collaborated with software engineering teams to improve deployment processes, platform reliability, and operational efficiency.",
        "Applied Site Reliability Engineering practices including automation, monitoring, capacity planning, and continuous service improvement.",
        "Improved infrastructure consistency and security through automated configuration management with Puppet."
    ]
    for b in bc_bullets:
        story.append(Paragraph(f"• {b}", bullet_style))

    # Levi9
    story.append(Paragraph(
        "<b>Senior DevOps Engineer</b> — Levi9 | Kyiv, Ukraine (2016 – 2019)", job_title_style))
    story.append(Paragraph("<i>Project: Improve Digital</i>", body_style))
    levi_bullets = [
        "Led the migration of production infrastructure from hosted environments to AWS.",
        "Managed Linux infrastructure using Puppet and Ansible.",
        "Built deployment automation and standardized infrastructure management processes.",
        "Optimized AWS infrastructure while improving platform reliability.",
        "Supported load balancing, VPN, DNS, LDAP, networking, and monitoring systems.",
        "Maintained ELK, Zabbix, and Spacewalk infrastructure.",
        "Supported CI/CD pipelines and automated deployment workflows."
    ]
    for b in levi_bullets:
        story.append(Paragraph(f"• {b}", bullet_style))

    # Cogniance - DevOps
    story.append(Paragraph(
        "<b>DevOps Engineer</b> — Cogniance | Kyiv, Ukraine (2015 – 2016)", job_title_style))
    story.append(
        Paragraph("<i>Project: Medicom Innovation Partner</i>", body_style))
    cog_devops = [
        "Designed cloud infrastructure architecture for a healthcare platform.",
        "Built automated deployment pipelines using Ansible.",
        "Improved deployment consistency through Infrastructure as Code practices.",
        "Collaborated closely with software engineers to improve software delivery and production stability."
    ]
    for b in cog_devops:
        story.append(Paragraph(f"• {b}", bullet_style))

    # Cogniance - Operations
    story.append(Paragraph(
        "<b>Operations Engineer</b> — Cogniance | Kyiv, Ukraine (2012 – 2015)", job_title_style))
    story.append(Paragraph("<i>Projects: CloudMade, Zigi</i>", body_style))
    cog_ops = [
        "Managed Linux production infrastructure supporting cloud-based applications.",
        "Automated deployments and operational tasks using Python and Bash.",
        "Designed scalable infrastructure for high-traffic production services.",
        "Administered PostgreSQL, MySQL, MongoDB, Redis, and HBase environments.",
        "Planned and implemented backup and disaster recovery strategies.",
        "Improved deployment reliability through automation and configuration management.",
        "Supported distributed applications running on AWS."
    ]
    for b in cog_ops:
        story.append(Paragraph(f"• {b}", bullet_style))

    # Cogniance - NOC
    story.append(Paragraph(
        "<b>NOC Engineer</b> — Cogniance | Kyiv, Ukraine (2010 – 2012)", job_title_style))
    cog_noc = [
        "Improved availability and reliability of production infrastructure.",
        "Managed monitoring, incident response, and production operations.",
        "Investigated networking, infrastructure, and application issues.",
        "Participated in infrastructure architecture improvements."
    ]
    for b in cog_noc:
        story.append(Paragraph(f"• {b}", bullet_style))

    # Volia
    story.append(Paragraph(
        "<b>Earlier Experience</b> — Data Center Volia | Kyiv, Ukraine", job_title_style))
    volia = [
        "<b>System Administrator (2009 – 2010):</b> Managed Linux hosting infrastructure, customer environments, and server administration.",
        "<b>Senior Technical Support Engineer (2007 – 2009):</b> Provided infrastructure support, troubleshooting, and data center operations. Mentored and trained junior engineers."
    ]
    for b in volia:
        story.append(Paragraph(f"• {b}", bullet_style))

    # Education
    add_section_header("EDUCATION")
    story.append(Paragraph(
        "<b>Specialist Degree in Microelectronics and Semiconductors</b>", job_title_style))
    story.append(Paragraph(
        "National Technical University of Ukraine 'Kyiv Polytechnic Institute'", body_style))

    # Languages
    add_section_header("LANGUAGES")
    story.append(
        Paragraph("• <b>English:</b> Professional Working Proficiency", bullet_style))
    story.append(Paragraph("• <b>Ukrainian:</b> Native", bullet_style))

    doc.build(story, canvasmaker=NumberedCanvas)


if __name__ == "__main__":
    output_filename = "Vadym_Zakrynychnyi_CV.pdf"
    create_pdf(output_filename)
    print("PDF created successfully!")
    print("File size:", os.path.getsize(output_filename))


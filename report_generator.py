
from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_report(records):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    elements = []

    elements.append(
        Paragraph(
            "Credential Security Audit Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph(
            "Generated: " +
            datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            ),
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph(
            "Executive Summary",
            styles["Heading2"]
        )
    )

    elements.append(
        Paragraph(
            "This report presents the results of a "
            "controlled password security assessment "
            "using synthetic test data.",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph(
            f"Total recorded assessments: {len(records)}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 15))

    table_data = [
        ["Module", "Result", "Risk"]
    ]

    for record in records:

        table_data.append([
            Paragraph(
                escape(str(record["Module"])),
                styles["Normal"]
            ),
            Paragraph(
                escape(str(record["Result"])),
                styles["Normal"]
            ),
            Paragraph(
                escape(str(record["Risk"])),
                styles["Normal"]
            )
        ])

    table = Table(
        table_data,
        colWidths=[140, 280, 100],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        (
            "BACKGROUND",
            (0, 0), (-1, 0),
            colors.HexColor("#16324F")
        ),
        (
            "TEXTCOLOR",
            (0, 0), (-1, 0),
            colors.white
        ),
        (
            "GRID",
            (0, 0), (-1, -1),
            0.5, colors.grey
        ),
        (
            "VALIGN",
            (0, 0), (-1, -1),
            "TOP"
        ),
        (
            "BOTTOMPADDING",
            (0, 0), (-1, -1),
            10
        ),
        (
            "ROWBACKGROUNDS",
            (0, 1), (-1, -1),
            [colors.white, colors.whitesmoke]
        )
    ]))

    elements.append(table)
    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Security Recommendations",
            styles["Heading2"]
        )
    )

    recommendations = [
        "Use long and unique passwords.",
        "Enable multi-factor authentication.",
        "Use Argon2id or another appropriate "
        "password hashing algorithm.",
        "Implement authentication rate limiting.",
        "Monitor suspicious login attempts.",
        "Avoid password reuse.",
        "Screen passwords against known weak passwords."
    ]

    for index, recommendation in enumerate(
        recommendations, start=1
    ):

        elements.append(
            Paragraph(
                f"{index}. {recommendation}",
                styles["Normal"]
            )
        )

        elements.append(Spacer(1, 6))

    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph(
            "Conclusion",
            styles["Heading2"]
        )
    )

    elements.append(
        Paragraph(
            "Password security assessment helps identify "
            "authentication weaknesses and supports "
            "the implementation of stronger security "
            "policies. All results in this report are "
            "educational estimates or lab demonstrations.",
            styles["Normal"]
        )
    )

    document.build(elements)

    buffer.seek(0)

    return buffer.getvalue()

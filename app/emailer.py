import smtplib
from email.message import EmailMessage
from app.settings import settings


def send_top_sales_email(rows):
    try:
        message = EmailMessage()
        message["Subject"] = "Top 10 sales days"
        message["From"] = settings.smtp_user
        message["To"] = settings.report_to

        lines = ["Top 10 days with highest sales", ""]

        for row in rows:
            lines.append(
                f"{row['sale_date']} | "
                f"Total: {row['total_sold']} | "
                f"Invoices: {row['invoice_count']}"
            )

        message.set_content("\n".join(lines))

        with smtplib.SMTP(settings.smtp_host, settings.smtp_port) as server:
            server.starttls()
            server.login(
                settings.smtp_user,
                settings.smtp_password,
            )

            server.send_message(message)

        print(
            f"Email sent successfully to {settings.report_to}"
        )

        return True

    except Exception as e:
        print(f"Error sending email: {e}")
        return False
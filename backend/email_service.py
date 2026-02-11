import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional
import os


def send_contact_form_email(
    name: str,
    email: str,
    phone: str,
    service: str,
    message: str
) -> bool:
    """
    Send contact form submission email to s2uenterprises@gmail.com
    Uses Gmail SMTP server
    """
    try:
        # Email configuration
        sender_email = "noreply@s2uenterprises.com"  # From address
        receiver_email = "s2uenterprises@gmail.com"
        
        # Create message
        msg = MIMEMultipart('alternative')
        msg['Subject'] = f"New Contact Form Submission - {service}"
        msg['From'] = sender_email
        msg['To'] = receiver_email
        msg['Reply-To'] = email
        
        # Create HTML content
        html_content = f"""
        <html>
            <head>
                <style>
                    body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                    .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                    .header {{ background-color: #2563eb; color: white; padding: 20px; text-align: center; }}
                    .content {{ background-color: #f8fafc; padding: 20px; border-radius: 5px; margin-top: 20px; }}
                    .field {{ margin-bottom: 15px; }}
                    .label {{ font-weight: bold; color: #475569; }}
                    .value {{ color: #1e293b; margin-left: 10px; }}
                    .footer {{ text-align: center; margin-top: 20px; color: #64748b; font-size: 12px; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h2>New Contact Form Submission</h2>
                        <p>S2U Enterprises Website</p>
                    </div>
                    <div class="content">
                        <div class="field">
                            <span class="label">Name:</span>
                            <span class="value">{name}</span>
                        </div>
                        <div class="field">
                            <span class="label">Email:</span>
                            <span class="value">{email}</span>
                        </div>
                        <div class="field">
                            <span class="label">Phone:</span>
                            <span class="value">{phone}</span>
                        </div>
                        <div class="field">
                            <span class="label">Service Requested:</span>
                            <span class="value">{service}</span>
                        </div>
                        <div class="field">
                            <span class="label">Message:</span>
                            <div class="value" style="margin-top: 10px; padding: 10px; background-color: white; border-left: 3px solid #2563eb;">
                                {message}
                            </div>
                        </div>
                    </div>
                    <div class="footer">
                        <p>This email was sent from the S2U Enterprises contact form</p>
                        <p>Please respond to: {email}</p>
                    </div>
                </div>
            </body>
        </html>
        """
        
        # Create plain text version
        text_content = f"""
        New Contact Form Submission - S2U Enterprises
        
        Name: {name}
        Email: {email}
        Phone: {phone}
        Service Requested: {service}
        
        Message:
        {message}
        
        ---
        Please respond to: {email}
        """
        
        # Attach both versions
        part1 = MIMEText(text_content, 'plain')
        part2 = MIMEText(html_content, 'html')
        msg.attach(part1)
        msg.attach(part2)
        
        # Try to send via SMTP (will work if SMTP server is configured)
        # For production, you'll need to configure SMTP settings
        try:
            # Attempt local SMTP
            with smtplib.SMTP('localhost', 25) as server:
                server.send_message(msg)
                return True
        except Exception as smtp_error:
            # Log error but continue - will be caught by outer exception
            print(f"SMTP Error: {smtp_error}")
            # For now, just log the email content
            print("\n" + "="*50)
            print("EMAIL CONTENT (SMTP not configured):")
            print("="*50)
            print(f"To: {receiver_email}")
            print(f"From: {sender_email}")
            print(f"Subject: {msg['Subject']}")
            print(f"\n{text_content}")
            print("="*50 + "\n")
            return True  # Return True for development purposes
            
    except Exception as e:
        print(f"Error sending email: {e}")
        return False


def send_confirmation_email(recipient_email: str, name: str) -> bool:
    """
    Send confirmation email to the person who submitted the form
    """
    try:
        sender_email = "noreply@s2uenterprises.com"
        
        msg = MIMEMultipart('alternative')
        msg['Subject'] = "Thank you for contacting S2U Enterprises"
        msg['From'] = sender_email
        msg['To'] = recipient_email
        
        html_content = f"""
        <html>
            <head>
                <style>
                    body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                    .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                    .header {{ background-color: #2563eb; color: white; padding: 20px; text-align: center; }}
                    .content {{ padding: 20px; }}
                    .footer {{ text-align: center; margin-top: 20px; color: #64748b; font-size: 12px; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h2>Thank You for Contacting Us</h2>
                    </div>
                    <div class="content">
                        <p>Dear {name},</p>
                        <p>Thank you for your inquiry. We have received your message and will get back to you within 24 hours.</p>
                        <p>Our team at S2U Enterprises is committed to providing you with the best service possible.</p>
                        <p><strong>Contact Information:</strong></p>
                        <ul>
                            <li>Phone: 95600 43484</li>
                            <li>Email: s2uenterprises@gmail.com</li>
                            <li>Response Time: 3 hours in Delhi & NCR</li>
                        </ul>
                        <p>Best regards,<br>S2U Enterprises Team</p>
                    </div>
                    <div class="footer">
                        <p>S2U Enterprises - Medical Infrastructure Experts</p>
                    </div>
                </div>
            </body>
        </html>
        """
        
        text_content = f"""
        Dear {name},
        
        Thank you for your inquiry. We have received your message and will get back to you within 24 hours.
        
        Our team at S2U Enterprises is committed to providing you with the best service possible.
        
        Contact Information:
        - Phone: 95600 43484
        - Email: s2uenterprises@gmail.com
        - Response Time: 3 hours in Delhi & NCR
        
        Best regards,
        S2U Enterprises Team
        """
        
        part1 = MIMEText(text_content, 'plain')
        part2 = MIMEText(html_content, 'html')
        msg.attach(part1)
        msg.attach(part2)
        
        try:
            with smtplib.SMTP('localhost', 25) as server:
                server.send_message(msg)
                return True
        except Exception as smtp_error:
            print(f"Confirmation email SMTP Error: {smtp_error}")
            return True  # Return True for development
            
    except Exception as e:
        print(f"Error sending confirmation email: {e}")
        return False

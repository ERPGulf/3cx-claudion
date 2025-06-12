import frappe

import requests 
@frappe.whitelist(allow_guest=True)
def log_request_source(*args, **kwargs):
    """Greet the user by name."""
    ip_address = (
        frappe.local.request.headers.get("X-Forwarded-For")
        or frappe.local.request.remote_addr
    )
    api_endpoint = frappe.local.request.path
    request_method = frappe.local.request.method
    if "claudion_3cx" in api_endpoint:
        frappe.get_doc(
            {
                "doctype": "api_log",
                "title": ip_address,
                "desc": api_endpoint,
                "request_method": request_method,
            }
        ).insert(ignore_permissions=True)


@frappe.whitelist(allow_guest=True)
def log_api(*args, **kwargs):
    """Log API."""
    # frappe.throw("hello")
    # frappe.log_error("An api reported")
    # frappe.get_doc({"doctype": "api_log", "title": "Your Title", "desc": "Your Description"}).insert(ignore_permissions=True)
    pass


@frappe.whitelist(allow_guest=True)
def whoami(*args, **kwargs):
    # frappe.throw("hello")
    # frappe.log_error("An api reported")
    # frappe.get_doc({"doctype": "api_log", "title": "Your Title", "desc": "Your Description"}).insert(ignore_permissions=True)
    return frappe.session.user


# @frappe.whitelist(allow_guest=True)
# def get_contact_by_phone(phone="+97455124924"):
#     from werkzeug.wrappers import Response
#     import json
    
#     response = {
#         "contact": {
#             "id": 123456,
#             "firstname": "John",
#             "lastname": "Doe",
#             "company": "3CX Ltd",
#             "email": "husna@htsqatar.com",
#             "businessphone": phone,
#             "businessphone2": phone,
#             "mobilephone": phone,
#             "mobilephone2": phone,
#             "url": "https://crm.example.com/show?ContactID=123456",
#             "customvalue": "my_custom_value",
#         }
#     }
#     return Response(json.dumps(response), status=200, content_type="application/json")

#     # Sample contact data for demonstration
#     contacts = [
#         {
#             "active": False,
#             "address": None,
#             "company_id": None,
#             "phone": "+917306204060",
#             "email": "superman@gmail.com",
#             "id": 432,
#             "job_title": None,
#             "language": "en",
#             "name": "Super Man",
#             "time_zone": "Chennai",
#             "custom_fields": {
#                 "department": "Production",
#                 "fb_profile": "https://www.facebook.com/superman.567384",
#                 "permanent": True,
#             },
#         }
#     ]

#     # Filter contacts by phone number
#     filtered_contacts = [contact for contact in contacts if contact["phone"] == phone]

#     # Define the default response template
#     response = {
#         "contact": {
#             "id": 123456,
#             "firstname": "John",
#             "lastname": "Doe",
#             "company": "3CX Ltd",
#             "email": "husna@htsqatar.com",
#             "businessphone": phone,
#             "businessphone2": phone,
#             "mobilephone": phone,
#             "mobilephone2": phone,
#             "url": "https://crm.example.com/show?ContactID=123456",
#             "customvalue": "my_custom_value",
#         }
#     }

#     if filtered_contacts:
#         contact = filtered_contacts[0]
#         response["contact"]["id"] = contact["id"] or 123456
#         response["contact"]["firstname"] = (
#             contact["name"].split(" ")[0] if contact["name"] else "John"
#         )
#         response["contact"]["lastname"] = (
#             contact["name"].split(" ")[1]
#             if contact["name"] and len(contact["name"].split(" ")) > 1
#             else "Doe"
#         )
#         response["contact"]["company"] = "3CX Ltd"
#         response["contact"]["email"] = contact["email"] or phone
#         response["contact"]["businessphone"] = contact["phone"] or phone
#         response["contact"]["businessphone2"] = contact["phone"] or phone
#         response["contact"]["mobilephone"] = contact["phone"] or phone
#         response["contact"]["mobilephone2"] = contact["phone"] or phone
#         response["contact"]["url"] = (
#             f"https://crm.example.com/show?ContactID={contact['id']}"
#             if contact["id"]
#             else "https://crm.example.com/show?ContactID=123456"
#         )

#     else:
#         create_call(phone)

#     return response

import frappe
from datetime import datetime

@frappe.whitelist(allow_guest=True)
def get_contact_by_phone(phone="+97455124924"):
    """
    Returns contact info based on phone number.
    If not found, logs the call with default contact info.
    """
    # Sample contact list (replace this with a real DB query in production)
    contacts = [
        {
            "active": True,
            "address": None,
            "company_id": None,
            "phone": "+917306204060",
            "email": "superman@gmail.com",
            "id": 432,
            "name": "Super Man",
        }
    ]

    # Default response
    response = {
        "contact": {
            "id": 123456,
            "firstname": "John",
            "lastname": "Doe",
            "company": "3CX Ltd",
            "email": "husna@htsqatar.com",
            "businessphone": phone,
            "businessphone2": phone,
            "mobilephone": phone,
            "mobilephone2": phone,
            "url": "https://crm.example.com/show?ContactID=123456",
            "customvalue": "my_custom_value",
        }
    }

    # Filter by phone
    filtered_contacts = [contact for contact in contacts if contact["phone"] == phone]

    if filtered_contacts:
        contact = filtered_contacts[0]
        response["contact"]["id"] = contact["id"]
        response["contact"]["firstname"] = contact["name"].split(" ")[0]
        response["contact"]["lastname"] = (
            contact["name"].split(" ")[1] if len(contact["name"].split(" ")) > 1 else ""
        )
        response["contact"]["email"] = contact["email"]
        response["contact"]["businessphone"] = contact["phone"]
        response["contact"]["businessphone2"] = contact["phone"]
        response["contact"]["mobilephone"] = contact["phone"]
        response["contact"]["mobilephone2"] = contact["phone"]
        response["contact"]["url"] = f"https://crm.example.com/show?ContactID={contact['id']}"
    else:
        # Contact not found: log the attempt with contact info
        create_call(
            phone=phone,
            business_phone=response["contact"]["businessphone"],
            business_phone2=response["contact"]["businessphone2"]
        )

    return response
# @frappe.whitelist(allow_guest=True)
# def create_call(phone):
#     """Fuction creating call log"""
#     error_message = (
#         f"Contact with phone number {phone} not found - logged as a missing contact."
#     )
#     frappe.log_error(error_message, "Contact Not Found Error")

# @frappe.whitelist(allow_guest=True)
# def create_call(phone, duration=None, call_time=None, 
#                 call_status="Missed", agent=None, business_phone=None, business_phone2=None):

#     crm_url = "https://click.frappe.cloud/api/method/claudion_3cx.api.calls.create_lead_from_call"
#     call_time = call_time or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#     payload = {
#         "phone": phone,
#         "title": f"Caller from {phone}",
#         "lead_owner": agent or "administrator@click.com",
#         "status": "Opportunity",
#         "source": "Sales",
#         "qualification_status": "Unqualified",
#         "market_segment": "SME",
#         "industry": "telecom",
#         "city": "Doha",
#         "country": "Qatar",
#         "language": "en",
#         "annual_revenue": 0,
#         "request_type": "Call Log",
#         "notes": [{
#             "note": f"Call Status: {call_status}\nDuration: {duration or 'N/A'}\nLogged from API on {call_time}"
#         }]
#     }

#     try:
#         response = requests.post(crm_url, json={"data": payload})
#         frappe.logger().info(f"CRM Response [{response.status_code}]: {response.text}")
#         response.raise_for_status()
#     except Exception as e:
#         frappe.log_error(f"❌ Failed to create lead in CRM: {str(e)}", "CRM Lead Creation Error")



# import frappe
# from datetime import datetime

# @frappe.whitelist(allow_guest=True)
# def create_call(phone,duration=None, call_time=None, 
#                 call_status="Attended", agent=None, business_phone=None, business_phone2=None):
#     """
#     Function to create a call log when a contact is not found.

#     Parameters:
#     - phone (str): The phone number that was called.
#     - caller_id (str): The ID of the person making the call.
#     - receiver_id (str): The ID of the person receiving the call.
#     - call_duration (str): The duration of the call (e.g., "5m 30s").
#     - call_time (str): The time the call was made. If not provided, it will use the current timestamp.
#     - call_status (str): The status of the call (e.g., "Missed", "Completed", "Failed"). Default is "Missed".
#     - contact_id (str): The ID of the contact in the system (if known).
#     - business_phone (str): The primary business phone number of the contact.
#     - business_phone2 (str): The secondary business phone number of the contact.
#     """

#     # Use the provided call time or set to the current time
#     call_time = call_time or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#     # try:
#     #     numeric_duration = float(duration)
#     #     if numeric_duration > 0:
#     #         call_status = "Attended"
#     #     else:
#     #         call_status = "Missed"
#     # except (ValueError, TypeError):
#     #     call_status = "Missed"

#     # Capture request details
#     ip_address = (
#         frappe.local.request.headers.get("X-Forwarded-For")
#         or frappe.local.request.remote_addr
#     )
#     api_endpoint = frappe.local.request.path
#     request_method = frappe.local.request.method
#     if not duration or duration.strip().upper() == "N/A":
#         call_status = "Missed"
#     else:
#         call_status = "Attended"

#     # Construct detailed error message
#     error_message = f"""
#     🚨 Contact Not Found Error:
#     ---------------------------------
#     📞 Phone Number: {phone}
#     🆔 Contact ID: {agent or "Unknown"}
#     ☎️ Business Phone 1: {business_phone or "N/A"}
#     ☎️ Business Phone 2: {business_phone2 or "N/A"}
#     🕒 Call Time: {call_time}
#     ⏳ Call Duration: {duration or "N/A"}
#     📌 Call Status: {call_status}
#     🌐 API Endpoint: {api_endpoint}
#     🏷 Request Method: {request_method}
#     🌍 Client IP: {ip_address}
#     """

#     # Log the error with detailed parameters
#     frappe.log_error(error_message, "📞 Contact Not Found")
# import frappe
# from datetime import datetime

# @frappe.whitelist(allow_guest=True)
# def create_call(phone, duration=None, call_time=None,
#                 call_status="Attended", agent=None,
#                 business_phone=None, business_phone2=None):

#     # Set current time if call_time is not provided
#     call_time = call_time or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#     # Determine call status based on duration
#     if not duration or duration.strip().upper() == "N/A":
#         call_status = "Missed"
#     else:
#         call_status = "Attended"

#     # Capture request meta
#     ip_address = (
#         frappe.local.request.headers.get("X-Forwarded-For")
#         or frappe.local.request.remote_addr
#     )
#     api_endpoint = frappe.local.request.path
#     request_method = frappe.local.request.method

#     # Compose the description
#     description = f"""
#     <p><strong>Contact Not Found - Call Log</strong></p>
#     <ul>
#         <li><strong>Phone:</strong> {phone}</li>
#         <li><strong>Business Phone 1:</strong> {business_phone or "N/A"}</li>
#         <li><strong>Business Phone 2:</strong> {business_phone2 or "N/A"}</li>
#         <li><strong>Call Time:</strong> {call_time}</li>
#         <li><strong>Call Duration:</strong> {duration or "N/A"}</li>
#         <li><strong>Status:</strong> {call_status}</li>
#         <li><strong>Agent:</strong> {agent or "Unknown"}</li>
#         <li><strong>Client IP:</strong> {ip_address}</li>
#         <li><strong>API Endpoint:</strong> {api_endpoint}</li>
#         <li><strong>Method:</strong> {request_method}</li>
#     </ul>
#     """

#     # Create new HD Ticket
#     doc = frappe.get_doc({
#         "doctype": "HD Ticket",
#         "subject": f"📞 Call from {phone} - {call_status}",
#         "status": "Open",
#         "priority": "Medium",
#         "description": description.strip(),
#         "ticket_type": "Unspecified",
#         "raised_by": "auto-call@system.local",  # replace with an actual email or logic if needed
#         "opening_date": datetime.now().date().isoformat(),
#         "opening_time": datetime.now().time().isoformat(timespec='seconds')
#     })
#     frappe.set_user("Administrator")
#     doc.insert(ignore_permissions=True)
#     frappe.db.commit()

#     return {"message": "HD Ticket created successfully", "ticket_id": doc.name}
import frappe
from datetime import datetime

@frappe.whitelist(allow_guest=True)
def create_call(phone, duration=None, call_time=None,
                call_status="Attended", agent=None,
                business_phone=None, business_phone2=None):

    # Set current time if call_time is not provided
    call_time = call_time or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Determine call status based on duration
    if not duration or duration.strip().upper() == "N/A":
        call_status = "Missed"
    else:
        call_status = "Attended"

    # Capture request meta
    ip_address = (
        frappe.local.request.headers.get("X-Forwarded-For")
        or frappe.local.request.remote_addr
    )
    api_endpoint = frappe.local.request.path
    request_method = frappe.local.request.method

    # Compose the description
    description = f"""
    <p><strong>Contact Not Found - Call Log</strong></p>
    <ul>
        <li><strong>Phone:</strong> {phone}</li>
        <li><strong>Business Phone 1:</strong> {business_phone or "N/A"}</li>
        <li><strong>Business Phone 2:</strong> {business_phone2 or "N/A"}</li>
        <li><strong>Call Time:</strong> {call_time}</li>
        <li><strong>Call Duration:</strong> {duration or "N/A"}</li>
        <li><strong>Status:</strong> {call_status}</li>
        <li><strong>Agent:</strong> {agent or "Unknown"}</li>
        <li><strong>Client IP:</strong> {ip_address}</li>
        <li><strong>API Endpoint:</strong> {api_endpoint}</li>
        <li><strong>Method:</strong> {request_method}</li>
    </ul>
    """

    # Dummy subject detail
    subject_details = "APPOINTMENT, REPORT, DOCTOR AVAILABILITY, WORKING HOURS, INSURANCE COVERED, SPECIALITY"

    # Create new HD Ticket
    doc = frappe.get_doc({
        "doctype": "HD Ticket",
        "subject": subject_details,
        "custom_subject__99______":"APPOINTMENT",
        "status": "Open",
        "priority": "Medium",
        "description": description.strip(),
        "ticket_type": "Unspecified",
        "raised_by": "auto-call@system.local",  # replace with logic if needed
        "opening_date": datetime.now().date().isoformat(),
        "opening_time": datetime.now().time().isoformat(timespec='seconds'),
        "custom_customer_id": phone  # Store customer phone here
    })

    frappe.set_user("Administrator")
    doc.insert(ignore_permissions=True)
    frappe.db.commit()

    return {"message": "HD Ticket created successfully", "ticket_id": doc.name}


    # Store the call log in the "API Log"   Doct  ype
@frappe.whitelist(allow_guest=True)
def create_lead_from_call(data=None):
    import json

    if isinstance(data, str):
        data = json.loads(data)

    frappe.log_error(f"📥 Incoming Lead Data: {frappe.as_json(data)}", "Lead API Debug")

    phone = data.get("phone", "").strip()
    if not phone:
        phone = "Unknown"

    lead_name = f"Caller from {phone}" if phone != "Unknown" else "Unknown Caller"

    lead = frappe.get_doc({
        "doctype": "Lead",
        "lead_name": lead_name,
        "first_name": data.get("first_name", "Unknown"),
        "last_name": data.get("last_name", "Unknown"),
        "title": data.get("title", lead_name),
        "company": data.get("company", "Click"),
        "phone": phone if phone != "Unknown" else "",
        "mobile_no": phone if phone != "Unknown" else "",
        "email_id": data.get("email_id", f"na+{phone}@clicksolutionsglobal.com") if phone != "Unknown" else "",
        "lead_owner": data.get("lead_owner", "administrator@click.com"),
        "status": data.get("status", "Opportunity"),
        "source": data.get("source", "Sales"),
        "qualification_status": data.get("qualification_status", "Unqualified"),
        "market_segment": data.get("market_segment", "SME"),
        "industry": data.get("industry", "telecom"),
        "city": data.get("city", "Doha"),
        "country": data.get("country", "Qatar"),
        "language": data.get("language", "en"),
        "annual_revenue": data.get("annual_revenue", 0),
        "request_type": data.get("request_type", "Call Log")
    })

    lead.insert(ignore_permissions=True)

    notes = data.get("notes")
    if notes:
        for note in notes:
            lead.add_comment("Comment", note=note.get("note"))

    frappe.db.commit()
    return {"message": "Lead created", "name": lead.name}

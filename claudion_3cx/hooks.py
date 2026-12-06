app_name = "claudion_3cx"
app_title = "Claudion 3Cx"
app_publisher = "ERPGulf"
app_description = "Integration with Frappe and 3CX "
app_email = "support@erpgulf.com"
app_license = "mit"
# required_apps = []

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/claudion_3cx/css/claudion_3cx.css"
# app_include_js = "/assets/claudion_3cx/js/claudion_3cx.js"

# include js, css files in header of web template
# web_include_css = "/assets/claudion_3cx/css/claudion_3cx.css"
# web_include_js = "/assets/claudion_3cx/js/claudion_3cx.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "claudion_3cx/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "claudion_3cx/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "claudion_3cx.utils.jinja_methods",
# 	"filters": "claudion_3cx.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "claudion_3cx.install.before_install"
# after_install = "claudion_3cx.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "claudion_3cx.uninstall.before_uninstall"
# after_uninstall = "claudion_3cx.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "claudion_3cx.utils.before_app_install"
# after_app_install = "claudion_3cx.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "claudion_3cx.utils.before_app_uninstall"
# after_app_uninstall = "claudion_3cx.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "claudion_3cx.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }
permission_query_conditions = {
    "Call Log": "claudion_3cx.claudion_3cx.calls.call_log_query_conditions",
}

has_permission = {
    "Call Log": "claudion_3cx.claudion_3cx.calls.has_call_log_permission",
}
# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

doc_events = {
    "CX3 Extension Status": {
        "on_update": "claudion_3cx.claudion_3cx.status_sync.on_extension_status_update"
    }
}

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"claudion_3cx.tasks.all"
# 	],
# 	"daily": [
# 		"claudion_3cx.tasks.daily"
# 	],
# 	"hourly": [
# 		"claudion_3cx.tasks.hourly"
# 	],
# 	"weekly": [
# 		"claudion_3cx.tasks.weekly"
# 	],
# 	"monthly": [
# 		"claudion_3cx.tasks.monthly"
# 	],
# }
scheduler_events = {
    "cron": {
        "* * * * *": [
            "claudion_3cx.claudion_3cx.status_sync.sync_extension_status"
        ],
        "57 23 * * *": [
            "claudion_3cx.claudion_3cx.status_sync.set_all_off_duty"
        ]
    }
}
# Testing
# -------

# before_tests = "claudion_3cx.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "claudion_3cx.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "claudion_3cx.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["claudion_3cx.utils.before_request"]
# after_request = ["claudion_3cx.utils.after_request"]

# Job Events
# ----------
# before_job = ["claudion_3cx.utils.before_job"]
# after_job = ["claudion_3cx.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"claudion_3cx.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }


# Live-DB customizations on the CX3 doctypes (export with: bench export-fixtures --app claudion_3cx)
fixtures = [
    {"doctype": "Custom DocPerm", "filters": [["parent", "in", ["CX3 Queue Log", "CX3 Status Log", "CX3 Extension Status"]]]},
    {"doctype": "Property Setter", "filters": [["doc_type", "in", ["CX3 Queue Log", "CX3 Status Log", "CX3 Extension Status"]]]},
]

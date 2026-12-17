"""The questions on the form. The same list drives training, checks and the page."""

FIELDS = [
    {
        "name": "gender",
        "label": "Gender",
        "kind": "choice",
        "options": {
            "F": "Female",
            "M": "Male",
        },
        "default": "F",
    },
    {
        "name": "ssc_percentage",
        "label": "10th marks (%)",
        "kind": "number",
        "min": 35,
        "max": 100,
        "step": 0.01,
        "default": 67,
    },
    {
        "name": "ssc_board",
        "label": "10th board",
        "kind": "choice",
        "options": {
            "Central": "Central",
            "Others": "Other",
        },
        "default": "Central",
    },
    {
        "name": "hsc_percentage",
        "label": "12th marks (%)",
        "kind": "number",
        "min": 35,
        "max": 100,
        "step": 0.01,
        "default": 66,
    },
    {
        "name": "hsc_board",
        "label": "12th board",
        "kind": "choice",
        "options": {
            "Central": "Central",
            "Others": "Other",
        },
        "default": "Central",
    },
    {
        "name": "hsc_subject",
        "label": "12th stream",
        "kind": "choice",
        "options": {
            "Arts": "Arts",
            "Commerce": "Commerce",
            "Science": "Science",
        },
        "default": "Commerce",
    },
    {
        "name": "degree_percentage",
        "label": "Degree marks (%)",
        "kind": "number",
        "min": 35,
        "max": 100,
        "step": 0.01,
        "default": 66,
    },
    {
        "name": "undergrad_degree",
        "label": "Degree",
        "kind": "choice",
        "options": {
            "Comm&Mgmt": "Commerce and management",
            "Sci&Tech": "Science and technology",
            "Others": "Other",
        },
        "default": "Comm&Mgmt",
    },
    {
        "name": "work_experience",
        "label": "Work experience",
        "kind": "choice",
        "options": {
            "Yes": "Yes",
            "No": "No",
        },
        "default": "No",
    },
    {
        "name": "emp_test_percentage",
        "label": "Employability test (%)",
        "kind": "number",
        "min": 35,
        "max": 100,
        "step": 0.01,
        "default": 72,
    },
    {
        "name": "specialisation",
        "label": "MBA specialisation",
        "kind": "choice",
        "options": {
            "Mkt&Fin": "Marketing and finance",
            "Mkt&HR": "Marketing and HR",
        },
        "default": "Mkt&Fin",
    },
    {
        "name": "mba_percent",
        "label": "MBA marks (%)",
        "kind": "number",
        "min": 35,
        "max": 100,
        "step": 0.01,
        "default": 62,
    },
]

COLUMNS = [field["name"] for field in FIELDS]
CHOICES = [field["name"] for field in FIELDS if field["kind"] == "choice"]
NUMBERS = [field["name"] for field in FIELDS if field["kind"] == "number"]

# PROJECT H5AI

**H5AI** is a project that the goal is to create a tool that replicates the behavior of h5ai. Programming language is *Python*.

## 📂 Project Structure
```
├── H5AI
│   ├── data
│   ├── __init__.py
│   ├── __pycache__
│   ├── static
│   ├── templates
│   ├── urls.py
│   └── views.py
├── manage.py
├── mysite
├── README.md
└── requirements.txt
```
* **manage.py** : The main tool for running Django commands (server, migrations, creating a superuser, etc.);
* **mysite** : Django project configuration directory;
* **data/** : Additional files, such as tagged JSON, cache, or other service data;
* **static/** : Static files (CSS, JS, icons, etc.) used in templates;
* **templates/** : HTML templates for displaying pages;
* **urls.py** : Routing for this application;
* **views.py** : Functions for processing requests and generating responses (displaying directories, opening files, etc.);
* **requirements** : List of Python dependencies required to run the project;

## ⚙️ Features

- display directory and files with additional information (name, type, size,    modification date);
- display directory tree;
- sort by name, size and modification date;
- search by name;
- add and remove tags (from 1 to 3 tags);
- display file formats (txt, html, json, js, css);
- open media files in a new window;
- back and forward buttons;

## 🚀 Installation

1. Clone the repository: 
```bash
    git clone git@github.com:EpitechWebAcademiePromo2026/W-WEB-502-PAR-2-1-H5AI-vivilia.louis-adore.git my_h5ai
    cd my_h5ai
```

2.  Create and activate a virtual environment:
```bash
    python -m venv venv
    source venv/bin/activate         # Linux/macOS
.   \venv\Scripts\activate           # Windows
```
3.  Set dependencies:
```bash
    pip install -r requirements.txt
```
4.  Run the server:
```bash
    python manage.py runserver 
``` 


## 📚 Requirements

- Python with Django or FastApi;

## 📝 Author

Developers : Vivilia LOUIS ADORE & Oleksandr HOLIKOV

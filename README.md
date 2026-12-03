# Cloud Computing Practical

### Practical Implementations | Python · Flask · AWS S3 · Web Technologies

A structured collection of hands-on implementations exploring fundamental cloud computing concepts, web application development, HTTP communication, file handling and cloud-based object storage.

This repository documents practical experiments undertaken as part of my academic learning in Cloud Computing. Each implementation focuses on understanding a specific technology, its underlying workflow and its practical application.

---

## Learning Areas

- **Web Application Development:** Building server-side applications using Python and Flask.
- **HTTP Communication:** Understanding request methods, routing and client-server interaction.
- **File Handling:** Implementing file upload, local storage and file retrieval workflows.
- **Cloud Object Storage:** Exploring Amazon S3 object access through web-based URLs.
- **Application Logic:** Implementing server-side processing and handling user input.

---

## Practical Implementations

### 01. Flask-Based File Upload and Retrieval

**Technologies:** Python, Flask, HTML

A web application demonstrating file upload and retrieval using Flask.

**Key Concepts:**
- Flask application routing
- HTTP GET and POST methods
- HTML form handling
- Server-side file processing
- Local file storage
- Serving uploaded files through application routes

**Implementation:** `01-flask-file-upload/`

### 02. Network-Based Calculator Using Flask

**Technologies:** Python, Flask, HTML, CSS

A browser-based calculator that accepts numerical inputs, processes arithmetic operations on the server and returns the calculated result.

**Key Concepts:**
- Client-server communication
- HTTP POST requests
- Flask route handling
- Form data processing
- Server-side computation
- Input validation and error handling

**Supported Operations:**
- Addition
- Subtraction
- Multiplication
- Division

**Implementation:** `02-network-calculator/`

### 03. Amazon S3 Object Access

**Technologies:** HTML, Amazon Web Services (AWS) S3

A basic implementation demonstrating how an HTML page can provide access to an object stored in Amazon S3.

**Key Concepts:**
- Cloud object storage
- Amazon S3 object URLs
- HTML hyperlinks
- Browser-based access to cloud-hosted resources

**Implementation:** `03-amazon-s3-object-access/`

*Note: Access to the S3 object depends on its configured permissions or an authorised URL.*

---

## Technologies Used

| Technology | Application |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Web page structure |
| CSS3 | Basic interface styling |
| AWS S3 | Cloud object storage |
| HTTP | Client-server communication |

---

## Running the Applications Locally

### Prerequisites

- Python 3.8 or later
- pip package manager
- A web browser

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/cloud-computing-practical.git
cd cloud-computing-practical
```

### 2. Install Flask

```bash
pip install flask
```

### 3. Run the File Upload Application

```bash
cd 01-flask-file-upload
python app.py
```

Open `http://127.0.0.1:5001` in your browser.

Ensure the `templates/index.html` file and `uploads` directory are present.

### 4. Run the Network Calculator

Open another terminal:

```bash
cd 02-network-calculator
python calculator.py
```

Open `http://127.0.0.1:5001` in your browser.

### 5. Explore the Amazon S3 Implementation

Open `03-amazon-s3-object-access/alankar.html` in a browser after configuring the appropriate S3 object URL and access permissions.

---

## Repository Structure

```text
cloud-computing-practicals/
│
├── 01-flask-file-upload/
├── 02-network-calculator/
├── 03-amazon-s3-object-access/
│
├── README.md
├── LICENSE
└── .gitignore
```
app.py → 01-flask-file-upload/app.py
calculator.py → 02-network-calculator/calculator.py
alankar.html → 03-amazon-s3-object-access/alankar.html
---

## Learning Outcomes

Through these implementations, I explored:

- Developing web applications using Python and Flask.
- Understanding the interaction between clients and servers.
- Processing HTTP requests and HTML form submissions.
- Implementing file upload and retrieval workflows.
- Exploring cloud object storage using Amazon S3.
- Understanding how backend application logic connects with web interfaces.

---

## Scope and Further Exploration

These implementations represent foundational practical exercises. They provide a starting point for exploring more advanced topics such as cloud deployment, scalable file storage, cloud networking, application security and distributed systems.

---

**Author:** Alankar Janawalekar  
**Academic Area:** Cloud Computing  
**Field:** Computer Science | Data Science & Artificial Intelligence

---

*This repository is maintained as a record of practical implementations, technical experimentation and continuous learning.*

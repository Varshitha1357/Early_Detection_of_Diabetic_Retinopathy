# Early Detection of Diabetic Retinopathy

A Flask-based web application that uses a pre-trained **InceptionV3** deep learning model to classify the severity of **Diabetic Retinopathy (DR)** from retinal fundus images. User authentication is powered by **IBM Cloudant** NoSQL database.

---

## Table of Contents

- [About the Project](#about-the-project)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [DR Classification Levels](#dr-classification-levels)
- [Screenshots](#screenshots)

---

## About the Project

**Diabetic Retinopathy (DR)** is a common complication of diabetes that causes damage to the blood vessels in the retina. If left untreated, it can lead to permanent vision loss. Early detection through retinal screening is critical but manual diagnosis by ophthalmologists is time-consuming and expensive.

This project uses **Transfer Learning** with an InceptionV3 model (trained on fundus images) to automatically detect and classify the severity of DR into five levels, and presents the results through an easy-to-use web interface.

---

## Features

- **User Registration & Login** — Secure authentication with IBM Cloudant database
- **Fundus Image Upload** — Upload retinal images directly through the browser
- **DR Severity Prediction** — Automated classification using the InceptionV3 deep learning model
- **5-Level Classification** — No DR, Mild, Moderate, Severe, and Proliferative DR
- **Visual DR Reference Guide** — Interactive SVG diagrams showing each DR severity level
- **Session Management** — Protected prediction page accessible only after login
- **Responsive UI** — Clean, medical-themed interface that works on all devices

---

## Tech Stack

| Component       | Technology                          |
|-----------------|-------------------------------------|
| Backend         | Python, Flask                       |
| Deep Learning   | TensorFlow / Keras (InceptionV3)    |
| Database        | IBM Cloudant (NoSQL)                |
| Frontend        | HTML5, CSS3, SVG                    |
| Image Processing| Pillow, NumPy                       |
| Environment     | python-dotenv                       |

---

## Project Structure

```
Early_Detection_of_Diabetic_Retinopathy/
│
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── pyproject.toml              # Project metadata & dependencies
├── .env                        # Environment variables (API keys - not committed)
├── .gitignore                  # Git ignore rules
├── .python-version             # Python version (3.11)
│
├── model/
│   └── Updated-Inception-diabetic-retinopathy.h5   # Pre-trained InceptionV3 model
│
├── static/
│   └── style.css               # Application stylesheet
│
├── templates/
│   ├── index.html              # Home page with eye diagrams & project info
│   ├── register.html           # User registration form
│   ├── login.html              # User login form
│   ├── prediction.html         # Image upload & DR prediction results
│   └── logout.html             # Logout confirmation page
│
└── uploads/                    # Uploaded fundus images (created at runtime)
```

---

## Installation

### Prerequisites

- Python 3.11+
- An [IBM Cloud](https://cloud.ibm.com/) account with a Cloudant service instance

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/Early_Detection_of_Diabetic_Retinopathy.git
   cd Early_Detection_of_Diabetic_Retinopathy
   ```

2. **Create a virtual environment and install dependencies**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   # source .venv/bin/activate   # macOS/Linux
   pip install -r requirements.txt
   ```

3. **Place the model file**

   Ensure the trained model `Updated-Inception-diabetic-retinopathy.h5` is inside the `model/` directory.

4. **Configure environment variables** (see [Configuration](#configuration))

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open in browser**
   ```
   http://localhost:5000
   ```

---

## Configuration

Create a `.env` file in the project root with your IBM Cloudant credentials:

```env
CLOUDANT_API_KEY=your_ibm_cloudant_api_key
CLOUDANT_URL=https://your-instance-bluemix.cloudantnosqldb.appdomain.cloud
CLOUDANT_DB_NAME=your_database_name
```

> **Note:** The `.env` file is listed in `.gitignore` and will not be committed to version control.

---

## Usage

1. **Home Page** (`/`) — Learn about diabetic retinopathy with annotated eye diagrams
2. **Register** (`/register`) — Create an account with your name, email, and password
3. **Login** (`/login`) — Log in with your registered email and password
4. **Prediction** (`/prediction`) — Upload a retinal fundus image and get the DR severity classification
5. **Logout** (`/logout`) — End your session securely

---

## DR Classification Levels

The model classifies fundus images into one of five severity levels:

| Level | Class                | Description                                                   |
|-------|----------------------|---------------------------------------------------------------|
| 0     | **No DR**            | Normal healthy retina with no signs of diabetic retinopathy   |
| 1     | **Mild NPDR**        | Mild nonproliferative DR — small microaneurysms present       |
| 2     | **Moderate NPDR**    | Moderate NPDR with hemorrhages and hard exudates              |
| 3     | **Severe NPDR**      | Extensive hemorrhages, cotton wool spots, and venous beading  |
| 4     | **Proliferative DR** | Advanced stage with neovascularization (new vessel growth)    |

---

## Application Workflow

```
User visits Home Page (/)
        │
        ├──► Register (/register)
        │       └──► Credentials stored in IBM Cloudant
        │
        └──► Login (/login)
                └──► Credentials verified from IBM Cloudant
                        │
                        └──► Prediction Page (/prediction)
                                ├──► Upload fundus image
                                ├──► Image resized to 299×299
                                ├──► InceptionV3 preprocessing
                                ├──► Model prediction (argmax)
                                └──► DR severity displayed
                                        │
                                        └──► Logout (/logout)
```

---

## License

This project is for educational and research purposes.

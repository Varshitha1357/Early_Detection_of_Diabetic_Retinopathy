import os
import numpy as np
from flask import Flask, render_template, request, redirect, url_for, session
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from tensorflow.keras.applications.inception_v3 import preprocess_input
from ibmcloudant.cloudant_v1 import CloudantV1, Document
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
app.secret_key = 'diabetic_retinopathy_secret_key_2024'

# ===== Load Pre-trained Model =====
MODEL_PATH = os.path.join('model', 'Updated-Inception-diabetic-retinopathy.h5')
model = load_model(MODEL_PATH)
print("✓ Model loaded successfully from:", MODEL_PATH)

# ===== DR Classification Labels =====
DR_CLASSES = {
    0: 'No DR',
    1: 'Mild',
    2: 'Moderate',
    3: 'Severe',
    4: 'Proliferative DR'
}

# ===== IBM Cloudant Database Configuration =====
CLOUDANT_API_KEY = os.getenv("CLOUDANT_API_KEY")
CLOUDANT_URL = os.getenv("CLOUDANT_URL")
CLOUDANT_DB_NAME = os.getenv("CLOUDANT_DB_NAME")

# Initialize Cloudant client
authenticator = IAMAuthenticator(CLOUDANT_API_KEY)
cloudant_client = CloudantV1(authenticator=authenticator)
cloudant_client.set_service_url(CLOUDANT_URL)

# Ensure the database exists (creates it if not present)
try:
    cloudant_client.put_database(db=CLOUDANT_DB_NAME).get_result()
    print(f"✓ Database '{CLOUDANT_DB_NAME}' created.")
except Exception:
    print(f"✓ Database '{CLOUDANT_DB_NAME}' already exists.")


def get_user(email):
    """Fetch a user document from Cloudant by email (used as _id)."""
    try:
        response = cloudant_client.get_document(
            db=CLOUDANT_DB_NAME,
            doc_id=email
        ).get_result()
        return response
    except Exception:
        return None


def save_user(email, name, password):
    """Create a new user document in Cloudant."""
    user_doc = Document(
        id=email,
        name=name,
        email=email,
        password=password
    )
    cloudant_client.post_document(
        db=CLOUDANT_DB_NAME,
        document=user_doc
    ).get_result()
    return True


# ===== Routes =====

@app.route('/')
def home():
    """Render the home page."""
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    """Handle user registration."""
    pred = ""
    if request.method == 'POST':
        name = request.form.get('name', '')
        email = request.form.get('email', '')
        password = request.form.get('password', '')

        existing_user = get_user(email)

        if existing_user:
            pred = "User already registered. Please login."
        else:
            try:
                save_user(email, name, password)
                pred = "Registration successful! Please login."
            except Exception as e:
                pred = f"Registration failed: {str(e)}"

    return render_template('register.html', pred=pred)


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Handle user login."""
    pred = ""
    if request.method == 'POST':
        email = request.form.get('email', '')
        password = request.form.get('password', '')

        user = get_user(email)

        if user is None:
            pred = "User not found. Please register first."
        elif user['password'] != password:
            pred = "Incorrect password. Please try again."
        else:
            session['logged_in'] = True
            session['email'] = email
            session['name'] = user['name']
            return redirect(url_for('prediction'))

    return render_template('login.html', pred=pred)


@app.route('/prediction', methods=['GET', 'POST'])
def prediction():
    """Handle image upload and DR prediction."""
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    prediction_text = ""

    if request.method == 'POST':
        if 'image' not in request.files:
            prediction_text = "No file uploaded."
        else:
            file = request.files['image']
            if file.filename == '':
                prediction_text = "No file selected."
            else:
                # Save uploaded file
                os.makedirs('uploads', exist_ok=True)
                filepath = os.path.join('uploads', file.filename)
                file.save(filepath)

                # Preprocess image for InceptionV3
                img = load_img(filepath, target_size=(299, 299))
                x = img_to_array(img)
                x = np.expand_dims(x, axis=0)
                x = preprocess_input(x)

                # Make prediction
                preds = model.predict(x)
                class_idx = np.argmax(preds, axis=1)[0]
                prediction_text = DR_CLASSES[class_idx]

    return render_template('prediction.html', prediction=prediction_text)


@app.route('/logout')
def logout():
    """Clear session and render logout page."""
    session.clear()
    return render_template('logout.html')


# ===== Main =====
if __name__ == '__main__':
    app.run(debug=True)

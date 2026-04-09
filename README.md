# ⚖️ BMI Calculator — Streamlit App

A clean, modern BMI (Body Mass Index) calculator built with Python and Streamlit.

**Formula:** `BMI = Weight (kg) / Height² (m²)`

---

## 📁 Project Structure

```
bmi_calculator/
├── app.py            # Main Streamlit application
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

---

## 🚀 How to Deploy (Step-by-Step)

### Step 1 — Create a GitHub Repository

1. Go to [github.com](https://github.com) and sign in
2. Click the **"+"** icon → **"New repository"**
3. Name it `bmi-calculator` (or any name you like)
4. Set it to **Public**
5. Click **"Create repository"**

---

### Step 2 — Upload Files to GitHub

**Option A: Upload via GitHub website (easiest)**

1. On your new repo page, click **"Add file"** → **"Upload files"**
2. Drag and drop `app.py`, `requirements.txt`, and `README.md`
3. Click **"Commit changes"**

**Option B: Use Git on your computer**

```bash
# Clone your new repo
git clone https://github.com/YOUR_USERNAME/bmi-calculator.git
cd bmi-calculator

# Copy app files into this folder, then:
git add .
git commit -m "Add BMI Calculator app"
git push origin main
```

---

### Step 3 — Deploy on Streamlit Community Cloud (Free)

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your **GitHub account**
3. Click **"New app"**
4. Fill in the fields:
   - **Repository:** `YOUR_USERNAME/bmi-calculator`
   - **Branch:** `main`
   - **Main file path:** `app.py`
5. Click **"Deploy!"**

Your app will be live at a public URL like:
`https://YOUR_USERNAME-bmi-calculator-app-xxxx.streamlit.app`

---

## 💻 Run Locally (Optional)

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

---

## 📊 BMI Categories

| Category     | BMI Range      |
|--------------|----------------|
| Underweight  | Below 18.5     |
| Normal Weight| 18.5 – 24.9    |
| Overweight   | 25.0 – 29.9    |
| Obese        | 30.0 and above |

> BMI is a screening tool, not a medical diagnosis. Consult a healthcare professional for personalized advice.

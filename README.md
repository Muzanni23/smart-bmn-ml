# Smart BMN ML Service

<div align="center">
  <img src="https://img.shields.io/badge/Project-BMN%20Machine%20Learning%20Service-0F172A?style=for-the-badge" alt="Project Badge">
  <img src="https://img.shields.io/badge/API-Flask-2563EB?style=for-the-badge&logo=flask&logoColor=white" alt="Flask Badge">
  <img src="https://img.shields.io/badge/Models-Linear%20Regression%20%7C%20Random%20Forest%20%7C%20XGBoost-06B6D4?style=for-the-badge" alt="Models Badge">
  <img src="https://img.shields.io/badge/Status-Completed-22C55E?style=for-the-badge" alt="Status Badge">
</div>

<p align="center">
  A lightweight machine learning service for predicting <b>BMN vehicle market value</b> using a Flask API, model training pipeline, and reusable prediction artifacts.
</p>

---

## 📌 Project Overview

This repository contains a machine learning service built for **BMN (Barang Milik Negara)** valuation use cases, especially for estimating the market value of government vehicles based on their characteristics.

The project combines:
- a **training pipeline** for comparing multiple regression models,
- a **prediction module** for inference,
- a **Flask API** for serving predictions,
- and a **Docker setup** for easier deployment.

This makes the repository useful not only as a machine learning experiment, but also as a practical prototype of an ML-powered service.

---

## 🎯 Business Problem

Determining the estimated market value of BMN vehicles can benefit from a more data-driven approach. A predictive service can help support:
- faster valuation estimation,
- more consistent analytical workflows,
- structured model comparison,
- and reusable prediction pipelines for operational systems.

This project is a practical prototype for applying machine learning to asset valuation scenarios.

---

## 🧠 Objectives

- Train machine learning models for BMN vehicle value prediction
- Compare multiple algorithms using regression metrics
- Automatically save the best-performing model
- Expose prediction and retraining functionality via API endpoints
- Build a reusable ML service architecture for future expansion

---

## 🏗 Architecture

This project is organized into three main layers:

### 1. API Layer
Handled by `app.py` using **Flask**.

Available endpoints:
- `GET /` → health check
- `POST /predict` → predict market value from input JSON
- `POST /train` → retrain models from provided data
- `GET /metrics` → return saved best-model metadata and evaluation metrics

### 2. Training Layer
Handled by `ml/trainer.py`.

Responsibilities:
- preprocessing input data,
- feature engineering,
- categorical encoding,
- model comparison,
- hyperparameter tuning,
- best model selection,
- artifact saving.

### 3. Prediction Layer
Handled by `ml/predictor.py`.

Responsibilities:
- loading the best saved model,
- loading encoders,
- transforming incoming input features,
- returning prediction results.

---

## 🤖 Models Used

The training pipeline compares the following regression algorithms:
- **Linear Regression**
- **Random Forest Regressor**
- **XGBoost Regressor**

The best model is selected automatically based on **R² score** and saved into:
- `ml/saved_models/`

---

## 🔍 Feature Engineering

The project generates and uses features such as:
- `umur` → vehicle age based on current year and acquisition year
- `harga_perolehan`
- `jarak_tempuh`
- encoded categorical variables:
  - `kondisi_saat_ini`
  - `jenis`
  - `merk`
  - `tipe`

Target variable:
- `nilai_pasar_real`

This setup reflects a practical regression pipeline for vehicle market value estimation.

---

## ⚙️ Tools & Technologies

- **Python**
- **Flask**
- **Pandas**
- **NumPy**
- **Scikit-learn**
- **XGBoost**
- **Joblib**
- **Docker**
- **OpenPyXL**

---

## 📊 Evaluation Metrics

Model performance is evaluated using:
- **MAE** — Mean Absolute Error
- **RMSE** — Root Mean Squared Error
- **R² Score** — coefficient of determination

These metrics are stored in the saved metadata so the best model can be tracked and reused.

---

## 📡 API Endpoints

### `GET /`
Returns service status.

### `POST /predict`
Predicts market value from input JSON.

Example request body:

```json
{
  "tahun_perolehan": 2020,
  "harga_perolehan": 300000000,
  "jarak_tempuh": 40000,
  "kondisi_saat_ini": "Baik",
  "jenis": "Mobil",
  "merk": "Toyota",
  "tipe": "Avanza"
}
```

Example response:

```json
{
  "prediction": 215000000
}
```

### `POST /train`
Retrains models using JSON data payload.

### `GET /metrics`
Returns the saved best model name and model metrics if available.

---

## 📁 Repository Structure

```text
.
├── app.py
├── Dockerfile
├── requirements.txt
├── ml/
│   ├── predictor.py
│   ├── trainer.py
│   └── saved_models/
└── README.md
```

---

## ▶️ How to Run

### Option 1 — Run locally
```bash
pip install -r requirements.txt
python app.py
```

The service will run on:
- `http://localhost:5001`

### Option 2 — Run with Docker
```bash
docker build -t smart-bmn-ml .
docker run -p 5001:5001 smart-bmn-ml
```

---

## 🧪 Training Flow

The training pipeline performs these steps:
1. load input data
2. create `umur` feature
3. encode categorical variables
4. split train and test data
5. train multiple models
6. evaluate each model
7. save all models
8. save the best model reference in `best_model.json`

This makes retraining simple and reproducible.

---

## 📦 Saved Artifacts

After training, the project stores artifacts such as:
- model `.pkl` files
- label encoder `.pkl` files
- `best_model.json`

These files enable prediction without retraining every time the service restarts.

---

## 📌 Analytical Highlights

- combines **machine learning + API serving** in one repository
- supports both **training** and **inference** workflows
- automatically selects the best-performing model
- includes basic deployment support through Docker
- suitable as a prototype for **ML service architecture**

---

## 🚀 Potential Improvements

Future improvements that can make this project even stronger:
- add input validation for API requests
- add a sample dataset and example training payload
- improve handling of unseen categorical values
- add model versioning and experiment tracking
- expose Swagger/OpenAPI documentation
- add authentication and rate limiting if used in production
- add unit tests for training and prediction modules

---

## 👨‍💻 Author

**Ahmad Muzanni**  
Data Analyst | Machine Learning Enthusiast  
- GitHub: [Muzanni23](https://github.com/Muzanni23)
- LinkedIn: [ahmad-muzanni](https://www.linkedin.com/in/ahmad-muzanni/?skipRedirect=true)
- Email: [muzanni.uye@gmail.com](mailto:muzanni.uye@gmail.com)

---

## ⭐ Why This Project Matters

This repository shows my ability to move beyond notebook-based analysis into a more practical machine learning engineering workflow — where models are trained, saved, and exposed through an API that can be integrated into larger systems.

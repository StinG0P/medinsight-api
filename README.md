# 🌾 MP Agri-Tech Advisor: Crop Recommendation System

An interactive, data-driven web application designed to recommend optimal crops based on the specific agronomic, soil, and climate profiles of Madhya Pradesh, India. This dashboard leverages machine learning to empower precision agriculture by analyzing vital soil metrics.

## 🛠️ Technical Architecture

* **Machine Learning:** Scikit-Learn (Random Forest) for predictive modeling based on Nitrogen (N), Phosphorus (P), Potassium (K), and pH metrics.
* **Frontend UI:** Streamlit for real-time, interactive parameter adjustments and dynamic data visualization.
* **Data Processing:** Pandas for handling, cleaning, and structuring regional agricultural datasets.
* **Domain Focus:** Custom-built logic specifically targeting the Madhya Pradesh agricultural life cycle (e.g., Soybean, Wheat, Gram, Mustard).

---

## 🚀 Quick Start (Local Run)

Follow these steps to get the dashboard running on your local machine:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/StinG0P/agri-tech-dashboard.git](https://github.com/StinG0P/agri-tech-dashboard.git)
   Install dependencies:

Ensure you have your virtual environment activated, then run:

pip install -r requirements.txt

Run the application:

streamlit run src/app.py

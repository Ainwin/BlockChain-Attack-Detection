# 🔐 Blockchain Attack Detection System

## 📋 Project Overview

XGBoost-based attack detection system for blockchain networks using the BNaT (Blockchain Network Attack Traffic) dataset. This project detects DDoS attacks, transaction flooding, and other malicious activities on blockchain networks using machine learning.

### Key Features
- **Dataset:** BNaT blockchain network attack dataset
- **Model:** XGBoost classifier for attack detection
- **Blockchain:** Local Ethereum network using Ganache
- **Attack Simulation:** Custom attack generators (DDoS, transaction flooding)
- **Detection:** Real-time attack detection from blockchain metrics
- **Dashboard:** Web-based visualization using Flask

---

## 👥 Team Structure

- **Member 1:** Project Lead & Environment Setup ✅ (COMPLETED)
- **Member 2:** BNaT Preprocessing & Feature Engineering
- **Member 3:** XGBoost Model Training
- **Member 4:** Blockchain & Traffic Metrics Collector
- **Member 5:** Attack Simulators
- **Member 6:** Detection Logic & Dashboard
- **Member 7:** Integration, Testing & Documentation

---

## 🚀 Getting Started

### Prerequisites

Before you begin, make sure you have:
- **Python 3.8 or higher** - [Download Python](https://www.python.org/downloads/)
- **Git** - [Download Git](https://git-scm.com/downloads)
- **VS Code** (recommended) - [Download VS Code](https://code.visualstudio.com/)
- **Node.js** (for Ganache) - [Download Node.js](https://nodejs.org/)

---

## 📥 Step 1: Clone the Repository
### Option A: Using Command Line

git clone https://github.com/Adarsh2003109/blockchain-attack-detection.git
cd blockchain-attack-detection


### Option B: Using VS Code

1. Open VS Code
2. Press `Ctrl + Shift + P` (Windows) or `Cmd + Shift + P` (Mac)
3. Type: `Git: Clone`
4. Paste: `https://github.com/Adarsh2003109/blockchain-attack-detection.git`
5. Choose a folder location
6. Click "Open" when prompted

---

## ⚙️ Step 2: Set Up Python Environment

### 2.1 Create Virtual Environment

**Windows (PowerShell):**
python -m venv venv


**Mac/Linux:**
python3 -m venv venv


### 2.2 Activate Virtual Environment

**Windows PowerShell:**
venv\Scripts\activate


**Mac/Linux:**
source venv/bin/activate


✅ **Success indicator:** You should see `(venv)` at the beginning of your terminal prompt.


### 2.3 Install Python Dependencies
pip install -r requirements.txt

This will install:
- pandas, numpy, scikit-learn
- xgboost
- web3, eth-account
- flask, flask-cors
- matplotlib, seaborn
- python-dotenv

---

## 🔧 Step 3: Install Ganache

### Ganache GUI (Recommended for Beginners)

1. Go to [https://archive.trufflesuite.com/ganache/](https://archive.trufflesuite.com/ganache/)
2. Download **Ganache** for your operating system
3. Install and run Ganache
4. Click **"Quickstart"** when it opens
5. Verify it shows: `RPC SERVER: HTTP://127.0.0.1:7545`
6. You should see 10 accounts, each with 100 ETH

**Keep Ganache running** while working on the project!

---

## ✅ Step 4: Verify Setup

Run the test script to make sure everything is working:
python test_setup.py

**Expected output:**
✓ pandas imported successfully
✓ numpy imported successfully
✓ xgboost imported successfully
✓ web3 imported successfully
✓ flask imported successfully
✓ Successfully connected to Ganache!




If all tests pass ✅, you're ready to start coding!

---

## 📁 Project Structure

### Main Folders

**`data/`** - Dataset files
- `data/bnat/` - Raw BNaT dataset (Merged_dataset, Worker_1_+_2, Worker_1_+_2_+_3)
- `data/processed/` - Processed data created by Member 2
  - `train_data.csv`, `test_data.csv`
  - `feature_scaler.pkl`, `feature_names.json`

**`models/`** - Trained machine learning models
- `xgboost_model.pkl` - Created by Member 3

**`scripts/`** - All Python scripts organized by member
- `scripts/preprocess/` - **Member 2** - Data preprocessing
  - `load_bnat_data.py`, `feature_extraction_bnat.py`
- `scripts/ml/` - **Member 3** - Model training
  - `train_xgboost.py`, `model_evaluation.py`
- `scripts/blockchain/` - **Member 4** - Blockchain metrics
  - `normal_traffic.py`, `metrics_collector.py`
- `scripts/attacks/` - **Member 5** - Attack simulators
  - `ddos_simulator.py`, `brute_simulator.py`
- `scripts/detection/` - **Member 6** - Detection logic
  - `detect_attacks.py`

**`app/`** - Web dashboard (Member 6)
- `app.py` - Flask backend
- `templates/dashboard.html` - Dashboard UI
- `static/js/dashboard.js` - JavaScript
- `static/css/style.css` - Styling

**`docs/`** - Documentation (Member 7)
- `setup_complete.md`, other documentation

**`tests/`** - Test files (Member 7)
- `test_preprocess.py`, `test_model.py`, `test_detection.py`

**`reports/`** - Generated reports
- `xgboost_metrics.json`, `xgboost_confusion_matrix.png`

### Root Files

- `requirements.txt` - Python dependencies
- `README.md` - This file
- `.gitignore` - Files to ignore in Git
- `test_setup.py` - Setup verification script
- `venv/` - Virtual environment folder (don't touch)



---

## 👨‍💻 Member-Specific Tasks

### 📊 Member 2: BNaT Preprocessing & Feature Engineering

**Your Folder:** `scripts/preprocess/`

**Tasks:**
1. Create `load_bnat_data.py` to read BNaT CSV files from `data/bnat/`
2. Create `feature_extraction_bnat.py` to:
   - Select 15-25 key features (packets, bytes, duration, ports, etc.)
   - Create train/test split (80/20)
   - Scale features using StandardScaler
3. Save outputs to `data/processed/`:
   - `train_data.csv`
   - `test_data.csv`
   - `feature_scaler.pkl`
   - `feature_names.json`
4. Create `docs/bnat_features.md` documenting chosen features

**After Completing Your Code:**
git add scripts/preprocess/
git add data/processed/
git add docs/bnat_features.md
git commit -m "Member 2: Add BNaT preprocessing and feature engineering"
git push



---

### 🤖 Member 3: XGBoost Model Training

**Your Folder:** `scripts/ml/`

**Tasks:**
1. Create `train_xgboost.py` to:
   - Load processed data from `data/processed/`
   - Train XGBoost classifier
   - Apply hyperparameter tuning
   - Save model to `models/xgboost_model.pkl`
2. Create `model_evaluation.py` to:
   - Generate metrics (accuracy, precision, recall, F1)
   - Create confusion matrix
   - Save to `reports/`

**After Completing Your Code:**
git add scripts/ml/
git add models/xgboost_model.pkl
git add reports/
git commit -m "Member 3: Add XGBoost training and evaluation"
git push


---

### ⛓️ Member 4: Blockchain & Traffic Metrics Collector

**Your Folder:** `scripts/blockchain/`

**Tasks:**
1. Create `normal_traffic.py` to:
   - Send 2-5 transactions/second between Ganache accounts
   - Simulate normal blockchain usage
2. Create `metrics_collector.py` to:
   - Collect metrics every 1-2 seconds (TPS, pending tx, gas price, block time)
   - Create function `metrics_to_features()` to convert to BNaT format
   - Save metrics to CSV or in-memory queue

**After Completing Your Code:**
git add scripts/blockchain/
git commit -m "Member 4: Add blockchain metrics collector and normal traffic"
git push



---

### 💥 Member 5: Attack Simulators

**Your Folder:** `scripts/attacks/`

**Tasks:**
1. Create `ddos_simulator.py` to:
   - Send high-volume transactions (100+ tx/s)
   - Configurable duration and intensity
   - Log start/end times
2. Create `brute_simulator.py` (optional):
   - Repeated failing contract calls
   - Invalid operations
3. Create `docs/attack_scenarios.md` documenting how to run attacks

**After Completing Your Code:**
git add scripts/attacks/
git add docs/attack_scenarios.md
git commit -m "Member 5: Add attack simulators"
git push



---

### 🖥️ Member 6: Detection Logic & Dashboard

**Your Folders:** `scripts/detection/` and `app/`



#### 1. What you will use from other members

From **Member 2 & Member 3 (ML)** you will **load**, not create:

- `models/xgboost_model.pkl`  
  Trained XGBoost model.

- `models/label_encoder.pkl`  
  Converts numeric predictions (0, 1, 2, …) back to labels like `NORMAL`, `DDOS`, etc.

- `data/processed/feature_scaler.pkl`  
  Scaler used during training. You must use the same scaler on live data.

- `data/processed/feature_names.json`  
  List of feature names in the exact order the model expects.

From **Member 4 (Blockchain metrics)** you will read:

- Latest metrics every second (TPS, mempool size, gas price, block time, …)  
- Either via a helper function (e.g. `get_latest_metrics()`) or a CSV/queue that they define.



#### 2. Your detection script: `scripts/detection/detect_attacks.py`

Create `scripts/detection/detect_attacks.py` to:

1. **At startup (run once):**
   - Load:
     - `models/xgboost_model.pkl`
     - `models/label_encoder.pkl`
     - `data/processed/feature_scaler.pkl`
     - `data/processed/feature_names.json`
   - Import the function or logic from Member 4 to get the latest metrics.

2. **In a loop (every 1–2 seconds):**
   - Read latest metrics from Member 4’s collector.
   - Build a feature vector in the **same order** as `feature_names.json`.
   - Apply the scaler to this vector.
   - Call the XGBoost model to get a numeric prediction.
   - Use the label encoder to convert the number to a string label  
     (e.g. `0 -> NORMAL`, `1 -> DDOS`, …).
   - Optionally get prediction probability/confidence.
   - Append a row to `detection_results.csv` with:
     - timestamp
     - metrics (TPS, mempool, etc.)
     - predicted label (NORMAL / DDOS / …)
     - confidence

`detection_results.csv` will be the single source of truth for the dashboard and for testing.



#### 3. Your Flask dashboard in `app/`

Create a simple Flask app inside `app/`:

- `app/app.py` – Flask backend
  - Expose APIs such as:
    - `GET /api/latest_status` → returns latest row from `detection_results.csv`
    - `GET /api/history` → returns last N rows for charts

- `app/templates/dashboard.html` – HTML layout of the dashboard.

- `app/static/js/dashboard.js` – Frontend logic:
  - Periodically call `/api/latest_status` and `/api/history`
  - Update:
    - Status indicator (NORMAL / ATTACK_xxx)
    - Line chart (Chart.js) for TPS + predicted label over time
    - Table with last ~20 detections

- `app/static/css/style.css` – Basic styling (colors for NORMAL vs ATTACK, layout, fonts).



#### 4. Dashboard requirements

Your dashboard should clearly show:

- **Current status:**  
  - Text + color, e.g. green for `NORMAL`, red for `ATTACK` / specific attack type.
- **Latest blockchain metrics:**  
  - TPS, mempool size, block time, gas price, etc.
- **Time-series chart:**  
  - TPS over time and corresponding prediction labels.
- **Recent detections table:**  
  - Last ~20 rows from `detection_results.csv`  
  - Columns: timestamp, TPS, mempool, prediction label, confidence.



#### 5. Git steps after completing your work

When your detection logic and dashboard are ready:


---

### 🧪 Member 7: Integration, Testing & Documentation

**Your Folders:** `tests/` and `docs/`

**Tasks:**
1. Create test files in `tests/`:
   - `test_preprocess.py` - Test feature extraction
   - `test_model.py` - Test model loading/prediction
   - `test_detection.py` - Test detection pipeline

2. Verify end-to-end workflow:
   - Start Ganache → metrics collector → normal traffic → detection → attack → detection flags ATTACK

3. Create documentation:
   - Update `docs/README.md` with full project documentation
   - Create `docs/demo_script.md` with presentation steps
   - Create `reports/demo_checklist.txt`

**After Completing Your Code:**
git add tests/
git add docs/
git commit -m "Member 7: Add tests and documentation"
git push


---

## 🔄 Git Workflow for Everyone

### Before Starting Work
Make sure you're on the main branch
git checkout main

Get latest changes from team
git pull


### While Working
Check what files you've changed
git status

Add your changes
git add <your-files>

Commit with a clear message
git commit -m "Member X: Description of what you did"

Push to GitHub
git push


---

## 🏃 Running the Project

### Start Ganache
Open Ganache GUI and click Quickstart

### Run Individual Components

**Member 2 - Preprocess data:**
python scripts/preprocess/load_bnat_data.py
python scripts/preprocess/feature_extraction_bnat.py

**Member 3 - Train model:**
python scripts/ml/train_xgboost.py
python scripts/ml/model_evaluation.py

**Member 4 - Collect metrics:**
python scripts/blockchain/metrics_collector.py

**Member 5 - Run attack:**
python scripts/attacks/ddos_simulator.py

**Member 6 - Run detection & dashboard:**
python scripts/detection/detect_attacks.py
python app/app.py


---

## 📚 Useful Resources

- **BNaT Dataset Docs:** https://avitech-vnu.github.io/BNaT/
- **XGBoost Documentation:** https://xgboost.readthedocs.io/
- **Web3.py Documentation:** https://web3py.readthedocs.io/
- **Flask Documentation:** https://flask.palletsprojects.com/
- **Git Basics:** https://git-scm.com/book/en/v2

---

## 📞 Need Help?

- Check `docs/setup_complete.md` for detailed setup info
- Run `python test_setup.py` to verify your environment
- Contact Member 1 (Adarsh) for repository/setup issues
- Contact respective members for task-specific questions

---


---

**Last Updated:** December 5, 2025  
**Repository:** https://github.com/Adarsh2003109/blockchain-attack-detection





















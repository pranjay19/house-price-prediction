# House Price Prediction App

This project is a machine learning web application that predicts house prices based on various structural and locational features. The interactive user interface is built with [Streamlit](https://streamlit.io/) to provide a seamless experience for real-time predictions.

## 🌟 Features

- **Interactive UI**: Enter property details using intuitive sliders and inputs (e.g., Living Area, Overall Quality, Garage Cars, Year Built, etc.).
- **Real-time Prediction**: Instantly get an estimated house price based on a pre-trained machine learning model.
- **Dockerized Setup**: Get the application running completely isolated in under 5 minutes using Docker.

## 📂 Project Structure

- `app/app.py`: Contains the main Streamlit application and UI logic.
- `models/`: Directory containing the pre-trained machine learning model (`model.pkl`).
- `Dockerfile` & `docker-compose.yml`: Configuration files for containerized setup.
- `requirements.txt`: Python dependencies required to run the project.
- `data/` & `notebooks/`: Contains exploratory data analysis and model training artifacts.

---

## 🚀 5-Minute Setup (Using Docker)

The easiest and most reliable way to run the application is using Docker. Ensure you have [Docker](https://docs.docker.com/get-docker/) and [Docker Compose](https://docs.docker.com/compose/install/) installed on your system.

### Step 1: Navigate to the project directory
Open your terminal and make sure you are in the project's root directory:
```bash
cd house-price-prediction
```

### Step 2: Build and Run with Docker Compose
Run the following command to spin up the application:
```bash
docker-compose up -d --build
```
*Note: This command builds the Docker image and starts the container in detached mode. The first build might take a couple of minutes while it downloads the dependencies.*

### Step 3: Access the Application
Once the container is running, open your web browser and navigate to:
**[http://localhost:8501](http://localhost:8501)**

### Stopping the Application
To stop the running container, use:
```bash
docker-compose down
```

---

## 💻 Manual Setup (Without Docker)

If you prefer to run the application locally on your machine without Docker:

1. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment:**
   - On **Windows**:
     ```bash
     venv\Scripts\activate
     ```
   - On **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Streamlit app:**
   ```bash
   streamlit run app/app.py
   ```
   
The app should now be accessible at `http://localhost:8501` in your browser.

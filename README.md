# 🧠 Smart Task Planner

Turn any goal or PDF into actionable tasks with AI planning.

## Features
- Enter a goal or upload a PDF to generate a step-by-step plan
- Uses Gemini LLM (via Google Generative AI SDK) for intelligent task breakdown
- FastAPI backend and Streamlit frontend
- Clean, interactive UI with table output

## Project Structure
```
smart-task-planner/
│
├── backend/
│   ├── main.py           # FastAPI app
│   ├── planner.py        # LLM integration and plan generation
│   └── requirements.txt  # Backend dependencies
│
├── frontend/
│   └── app.py            # Streamlit UI
│
└── README.md             # Project documentation
```

## Setup Instructions

### 1. Clone the repository
```
git clone <repo-url>
cd smart-task-planner
```

### 2. Backend Setup
- Go to the backend folder:
  ```
  cd backend
  ```
- Install dependencies:
  ```
  pip install -r requirements.txt
  ```
- Set your Google Gemini API key in a `.env` file:
  ```
  GEMINI_API_KEY=your_api_key_here
  ```
- Start the FastAPI server:
  ```
  uvicorn main:app --reload
  ```

### 3. Frontend Setup
- Open a new terminal and go to the frontend folder:
  ```
  cd ../frontend
  ```
- Install dependencies:
  ```
  pip install streamlit pandas PyPDF2 requests
  ```
- Run the Streamlit app:
  ```
  streamlit run app.py
  ```

## Usage
1. Open the Streamlit app in your browser (usually at http://localhost:8501)
2. Enter your goal or upload a PDF containing your goal/plan
3. Click **Generate Plan**
4. View your AI-generated, step-by-step task plan in a table

## Example
![screenshot](screenshot.png)

## Output Examples

Below are some example outputs from the Smart Task Planner:

![Task Plan Table Example 1](images/output1.png)
![Task Plan Table Example 2](images/output2.png)
![Task Plan Table Example 2](images/output3.png)

## Demo Video

Watch a demo of Smart Task Planner in action:

[![Demo Video](images/demo-video-thumbnail.png)](https://drive.google.com/file/d/162t17YmPi7em0v0rRxOAlq8Dw0gYdiie/view?usp=share_link)

Or download/view directly: [Demo Video on Google Drive (mp4)](https://drive.google.com/file/d/162t17YmPi7em0v0rRxOAlq8Dw0gYdiie/view?usp=share_link)

## Tech Stack
- Python, FastAPI, Streamlit
- Google Generative AI (Gemini)
- PyPDF2, pandas

## License
MIT

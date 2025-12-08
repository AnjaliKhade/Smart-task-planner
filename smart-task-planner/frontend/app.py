import streamlit as st
import requests
import json
import pandas as pd
st.set_page_config(page_title="Smart Task Planner", page_icon="🧠", layout="centered")

st.title("🧠 Smart Task Planner")
st.write("Turn any goal into actionable tasks with AI planning.")

# Input
goal = st.text_area("Enter your goal:", height=100)

# Button
if st.button("Generate Plan"):
    if not goal.strip():
        st.error("Please enter a goal.")
    else:
        with st.spinner("Generating your task plan..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/generate-plan",
                    json={"goal": goal}
                )
                if response.status_code == 200:
                    result = response.json()
                    st.success("Plan generated successfully!")
                    print(result)
                    # Parse tasks
                    tasks = result.get("tasks", [])
                    # If tasks is a string, clean and try to parse as JSON
                    if isinstance(tasks, str):
                        # Remove markdown code block markers if present
                        tasks_clean = tasks.strip()
                        if tasks_clean.startswith('```json'):
                            tasks_clean = tasks_clean[len('```json'):].strip()
                        if tasks_clean.startswith('```'):
                            tasks_clean = tasks_clean[len('```'):].strip()
                        if tasks_clean.endswith('```'):
                            tasks_clean = tasks_clean[:-len('```')].strip()
                        try:
                            tasks = json.loads(tasks_clean)
                        except Exception:
                            st.error("The model returned invalid JSON.")
                            tasks = None
                    if tasks:
                        st.markdown("""
                            <h2 style='text-align: center; color: #4F8BF9;'>📋 Your Task Plan</h2>
                            <p style='text-align: center; color: #555;'>Below is your AI-generated actionable plan. Each task includes its duration and dependencies.</p>
                        """, unsafe_allow_html=True)
                        if isinstance(tasks, list) and all(isinstance(t, dict) for t in tasks):
                            df = pd.DataFrame(tasks)
                            df = df.rename(columns={
                                "task name": "Task Name",
                                "estimated duration in days": "Duration (days)",
                                "task_name": "Task Name",
                                "estimated_duration_in_days": "Duration (days)",
                                "dependencies": "Dependencies"
                            })
                            if "Duration (days)" in df.columns:
                                df["Duration (days)"] = df["Duration (days)"].apply(lambda x: int(x) if isinstance(x, (int, float)) else x)
                            if "Dependencies" in df.columns:
                                df["Dependencies"] = df["Dependencies"].apply(lambda x: ", ".join(x) if isinstance(x, list) else str(x))
                            st.table(df)
                        else:
                            st.write("Could not parse tasks into a table.")
                    else:
                        st.error("No tasks found in response.")

                else:
                    st.error(f"Error: {response.status_code}")
                    st.code(response.text)

            except Exception as e:
                st.error("Could not connect to backend.")
                st.exception(e)

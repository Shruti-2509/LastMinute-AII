import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [task, setTask] = useState("");
  const [deadline, setDeadline] = useState("");
  const [tasks, setTasks] = useState([]);
  const [result, setResult] = useState(null);

  const addTask = () => {
    if (task.trim() === "") return;

    const newTask = {
      name: task,
      deadline: deadline,
    };

    setTasks([...tasks, newTask]);

    setTask("");
    setDeadline("");
  };

  const analyze = async () => {
    if (tasks.length === 0) {
      alert("Please add at least one task.");
      return;
    }

    const formattedTasks = tasks
      .map(
        (t) =>
          `${t.name} - Deadline: ${
            t.deadline ? t.deadline : "No deadline"
          }`
      )
      .join("\n");

    try {
      const response = await axios.post(
        "http://127.0.0.1:5000/prioritize",
        {
          tasks: formattedTasks,
        }
      );

      console.log(response.data);

      setResult(response.data);
    } catch (error) {
      console.error(error);
      alert("Could not connect to backend.");
    }
  };

  return (
    <div className="app">
      <div className="header">
        <h1>🚀 LastMinute AI</h1>
        <p>Your AI Productivity Companion</p>
      </div>

      <div className="inputBox">
        <input
          type="text"
          placeholder="Enter Task..."
          value={task}
          onChange={(e) => setTask(e.target.value)}
        />

        <input
          type="datetime-local"
          value={deadline}
          onChange={(e) => setDeadline(e.target.value)}
        />

        <button onClick={addTask}>Add Task</button>
      </div>

      <div className="taskList">
        {tasks.map((t, index) => (
          <div className="card" key={index}>
            <h3>{t.name}</h3>

            <p>
              <strong>Deadline:</strong>{" "}
              {t.deadline || "Not Specified"}
            </p>
          </div>
        ))}
      </div>

      <button className="analyzeBtn" onClick={analyze}>
        Analyze with AI
      </button>

      {result && (
        <div className="aiBox">

          <h2>🤖 AI Suggestions</h2>

          <div className="section">
            <h3>🔥 Highest Priority</h3>
            <p>{result.highestPriority}</p>
          </div>

          <div className="section">
            <h3>📋 Execution Order</h3>

            <ol>
              {result.executionOrder &&
                result.executionOrder.map((task, index) => (
                  <li key={index}>{task}</li>
                ))}
            </ol>
          </div>

          <div className="section">
            <h3>🗓 Today's Schedule</h3>

            <ul>
              {result.schedule &&
                result.schedule.map((item, index) => (
                  <li key={index}>{item}</li>
                ))}
            </ul>
          </div>

          <div className="section">
            <h3>⚠ Biggest Risk</h3>
            <p>{result.risk}</p>
          </div>

          <div className="section">
            <h3>💡 Productivity Tip</h3>
            <p>{result.tip}</p>
          </div>

          <div className="section">
            <h3>🚀 Start Now</h3>
            <p>{result.startNow}</p>
          </div>

        </div>
      )}
    </div>
  );
}

export default App;
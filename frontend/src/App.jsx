import { useState } from "react";
import axios from "axios";
import "./App.css";
import jsPDF from "jspdf";

export default function App() {
  const [prompt, setPrompt] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  // ✅ MAIN API CALL (SAFE)
  const generateProject = async () => {
    if (!prompt.trim()) {
      alert("Please enter a prompt");
      return;
    }

    setLoading(true);

    try {
      const res = await axios.post("http://127.0.0.1:8000/generate", {
        prompt,
      });

      setResult(res.data);
    } catch (err) {
      console.error("Backend error:", err);
      alert("Backend Error - check console or server");
    } finally {
      setLoading(false);
    }
  };

  // ✅ SAFE CARD COMPONENT
  const Card = ({ title, content }) => (
    <div className="card">
      <h2>{title}</h2>
      <pre>
        {typeof content === "string"
          ? content
          : JSON.stringify(content, null, 2)}
      </pre>
    </div>
  );

  return (
    <div className="container">
      <h1>🤖 AI Software Engineer Simulator</h1>

      {/* INPUT SECTION */}
      <div className="input-section">
        <input
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          placeholder="Build a Food Delivery App..."
        />

        <button onClick={generateProject} disabled={loading}>
          {loading ? "Generating..." : "Generate"}
        </button>

        {/* JSON DOWNLOAD */}
        <button
          onClick={() => {
            if (!result) return alert("No data yet");

            const blob = new Blob(
              [JSON.stringify(result, null, 2)],
              { type: "application/json" }
            );

            const url = URL.createObjectURL(blob);

            const a = document.createElement("a");
            a.href = url;
            a.download = "project.json";
            a.click();
          }}
        >
          💾 Download Project
        </button>

        {/* PDF EXPORT */}
        <button
          onClick={() => {
            if (!result) return alert("No data yet");

            const doc = new jsPDF();

            const content = `
AI SOFTWARE ENGINEER REPORT

Requirements:
${result?.requirements || ""}

Architecture:
${result?.architecture || ""}

Database:
${result?.database || ""}

Code:
${result?.code || ""}

Review:
${result?.review || ""}

Test Cases:
${result?.test_cases || ""}
            `;

            doc.text(content, 10, 10);
            doc.save("AI_Project_Report.pdf");
          }}
        >
          📄 Export PDF
        </button>
      </div>

      {/* LOADER */}
      {loading && (
        <div className="loader">
          <h2>⚡ AI Team Working...</h2>

          <div className="agents">
            <div>📋 Planner</div>
            <div>🏗 Architect</div>
            <div>🗄 Database Designer</div>
            <div>💻 Coder</div>
            <div>🔍 Reviewer</div>
            <div>🧪 Tester</div>
          </div>
        </div>
      )}

      {/* RESULTS */}
      {result && !loading && (
        <>
          <Card title="📋 Requirements" content={result.requirements} />
          <Card title="🏗 Architecture" content={result.architecture} />
          <Card title="🗄 Database Design" content={result.database} />
          <Card title="💻 Code" content={result.code} />
          <Card title="🔍 Review" content={result.review} />
          <Card title="🧪 Test Cases" content={result.test_cases} />
        </>
      )}
    </div>
  );
}
import "./App.css";
import { Scale, Upload, Send } from "lucide-react";
import { useState } from "react";
import { askQuestion } from "./services/api";

function App() {

  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const handleAsk = async () => {

    if (!question.trim()) return;

    try {
      const data = await askQuestion(question);
      setAnswer(data.answer);
    } catch (error) {
      console.error(error);
      setAnswer("Something went wrong.");
    }

  };

  return (
    <div className="container">

      <div className="header">
        <Scale size={36} />
        <h1>Legal AI Assistant</h1>
      </div>

      <p className="subtitle">
        Upload legal documents and ask questions using AI.
      </p>

      <div className="card">

        <div className="card-title">
          <Upload size={20} />
          <h3>Upload Documents</h3>
        </div>

        <div className="upload-box">
          Drag & Drop your PDF files here
        </div>

      </div>

      <div className="card">

        <h3>Ask a Question</h3>

        <textarea
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Ask a question..."
        />

        <button onClick={handleAsk}>
          <Send size={18} />
          Ask AI
        </button>

      </div>

      <div className="card">

        <h3>Answer</h3>

        <p>{answer}</p>

      </div>

    </div>
  );
}

export default App;
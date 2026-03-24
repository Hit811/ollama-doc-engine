import { useState } from "react";
import Viewer from "./Viewer";

function App() {
  const [prompt, setPrompt] = useState("");
  const [content, setContent] = useState("");

  const generate = async () => {
    const res = await fetch("http://localhost:8000/smart", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(prompt)
    });

    const data = await res.json();
    setContent(data.content);
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>Document Engine</h2>

      <textarea
        rows={5}
        style={{ width: "100%" }}
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
      />

      <button onClick={generate}>Generar</button>

      <hr />

      <Viewer content={content} />
    </div>
  );
}

export default App;

import { useState, useRef, useEffect } from "react";

export default function ChatBox() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const chatContainerRef = useRef(null);

  const handleKey = (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      handleSend();
    }
  };

  const handleSend = async () => {
    if (!question.trim()) return;

    const userMessage = { type: "user", content: question };
    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);
    setQuestion("");

    try {
      const res = await fetch("http://localhost:8000/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question }),
      });
      const data = await res.json();
      const botMessage = { type: "bot", content: data.answer };
      setMessages((prev) => [...prev, botMessage]);
    } catch (err) {
      const errorMessage = { type: "bot", content: "No se pudo contactar al servidor." };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  // Desplazarse al final cuando cambian los mensajes
  useEffect(() => {
    if (chatContainerRef.current) {
      chatContainerRef.current.scrollTop = chatContainerRef.current.scrollHeight;
    }
  }, [messages]);

  return (
    <div style={{ margin: "2rem auto", padding: "1rem", border: "1px solid #ccc", borderRadius: "8px", maxWidth: "1280px" }}>
      <h2 style={{ textAlign: "center" }}>Chat Municipal</h2>
      <div
        ref={chatContainerRef}
        style={{
            width: "80vw",
            height: "400px",
            overflowY: "auto",
            marginBottom: "1rem",
            padding: "1rem",
            borderRadius: "6px",
        }}
      >
        {messages.map((message, index) => (
          <div
            key={index}
            style={{
              display: "flex",
              maxWidth: "75rem",
              justifyContent: message.type === "user" ? "flex-end" : "flex-start",
              marginBottom: "0.5rem",
            }}
          >
            <div
              style={{
                maxWidth: "70%",
                padding: "0.75rem",
                borderRadius: "8px",
                backgroundColor: message.type === "user" ? "blue" : "#e9ecef",
                color: message.type === "user" ? "inherit" : "#000",
                wordBreak: "break-word",
              }}
            >
              {message.content}
            </div>
          </div>
        ))}
      </div>
      <textarea
        rows={3}
        placeholder="Escriba su consulta..."
        style={{ height: "1.5rem", maxWidth: "100%", width: "100%", marginBottom: "1rem", resize: "None" }}
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        onKeyDown={handleKey}
      />
      <button
        onClick={handleSend}
        disabled={loading || !question.trim()}
        style={{ width: "100%", padding: "0.5rem", borderRadius: "4px" }}
      >
        {loading ? "Enviando..." : "Enviar"}
      </button>
    </div>
  );
}
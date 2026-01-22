import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
import "./index.css";

class ErrorBoundary extends React.Component<
  { children: React.ReactNode },
  { hasError: boolean; error?: Error }
> {
  constructor(props: any) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError(error: Error) {
    return { hasError: true, error };
  }

  componentDidCatch(error: Error, errorInfo: any) {
    console.error("Error Boundary złapał błąd:", error, errorInfo);
  }

  render() {
    if (this.state.hasError) {
      return (
        <div style={{
          minHeight: "100vh",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          background: "#1a1a2e",
          color: "#eee",
          fontFamily: "monospace",
          padding: "2rem"
        }}>
          <h1 style={{ color: "#ff6b6b", marginBottom: "1rem", fontSize: "2rem" }}>
            ⚠️ Błąd aplikacji
          </h1>
          <pre style={{
            background: "#0f0f1e",
            padding: "1rem",
            borderRadius: "8px",
            maxWidth: "90%",
            overflow: "auto",
            fontSize: "0.9rem"
          }}>
            {this.state.error?.toString()}
          </pre>
          <p style={{ marginTop: "1rem", opacity: 0.7, fontSize: "0.9rem" }}>
            Sprawdź DevTools Console (F12) po szczegóły
          </p>
        </div>
      );
    }
    return this.props.children;
  }
}

const rootElement = document.getElementById("root");
if (!rootElement) {
  throw new Error("Brak elementu #root w DOM");
}

ReactDOM.createRoot(rootElement).render(
  <React.StrictMode>
    <ErrorBoundary>
      <App />
    </ErrorBoundary>
  </React.StrictMode>
);

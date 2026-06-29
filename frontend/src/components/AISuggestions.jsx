export default function AISuggestions({ result }) {
  return (
    <div className="ai-box">
      <h2>✨ AI Suggestions</h2>

      <pre>{result}</pre>
    </div>
  );
}
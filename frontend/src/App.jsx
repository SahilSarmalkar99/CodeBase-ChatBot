import React, { useState } from "react";
import axios from "axios";

export default function App() {
  const [type, setType] = useState("file");
  const [query, setQuery] = useState("");
  const [owner, setOwner] = useState("");
  const [repo, setRepo] = useState("");
  const [file, setFile] = useState(null);
  const [response, setResponse] = useState("");
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setResponse("");

    try {
      let payload;
      let config = {};

      if (type === "github") {
        payload = {
          type,
          owner,
          repo,
          query,
        };
        config = {
          headers: { "Content-Type": "application/json" },
        };
      } else {
        // For file upload (FormData)
        const formData = new FormData();
        formData.append("type", type);
        formData.append("query", query);
        formData.append("file", file);
        payload = formData;
        config = {
          headers: { "Content-Type": "multipart/form-data" },
        };
      }

      const res = await axios.post("http://127.0.0.1:5000/chatbot", payload, config);
      setResponse(res.data.response || "No response received.");
    } catch (error) {
      console.error(error);
      setResponse("Error: " + (error.response?.data?.error || error.message));
    }

    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gray-900 text-white flex flex-col items-center justify-center p-6">
      <div className="max-w-2xl w-full bg-gray-800 p-8 rounded-2xl shadow-xl">
        <h1 className="text-3xl font-bold mb-6 text-center">🤖 AI Code ChatBot</h1>

        <div className="flex justify-center gap-4 mb-6">
          <button
            onClick={() => setType("github")}
            className={`px-4 py-2 rounded-md ${type === "github" ? "bg-blue-500" : "bg-gray-600"}`}
          >
            GitHub
          </button>
          <button
            onClick={() => setType("file")}
            className={`px-4 py-2 rounded-md ${type === "file" ? "bg-blue-500" : "bg-gray-600"}`}
          >
            File Upload
          </button>
        </div>

        <form onSubmit={handleSubmit} className="flex flex-col gap-4">
          {type === "github" ? (
            <>
              <input
                type="text"
                placeholder="GitHub Owner"
                value={owner}
                onChange={(e) => setOwner(e.target.value)}
                className="p-2 bg-gray-700 rounded-md focus:outline-none"
                required
              />
              <input
                type="text"
                placeholder="Repository Name"
                value={repo}
                onChange={(e) => setRepo(e.target.value)}
                className="p-2 bg-gray-700 rounded-md focus:outline-none"
                required
              />
            </>
          ) : (
            <input
              type="file"
              onChange={handleFileChange}
              className="p-2 bg-gray-700 rounded-md"
              required
            />
          )}

          <textarea
            placeholder="Enter your query..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            className="p-2 bg-gray-700 rounded-md h-24 resize-none focus:outline-none"
            required
          />

          <button
            type="submit"
            disabled={loading}
            className="bg-blue-600 hover:bg-blue-700 px-4 py-2 rounded-md font-semibold transition"
          >
            {loading ? "Processing..." : "Ask"}
          </button>
        </form>

        {response && (
          <div className="mt-6 bg-gray-700 p-4 rounded-md">
            <h2 className="text-xl font-semibold mb-2">Response:</h2>
            <p className="whitespace-pre-wrap">{response}</p>
          </div>
        )}
      </div>
    </div>
  );
}

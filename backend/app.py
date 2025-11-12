from flask import Flask, request, jsonify
from GitFolderExt import gitBot
from FileAiBot import fileBot
import os
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

@app.route('/chatbot', methods=["POST"])
def chatbot():
    res = ""

    type_ = request.form.get("type") or (request.json and request.json.get("type"))
    query = request.form.get("query") or (request.json and request.json.get("query"))

    if type_ == "github":
        data = request.get_json()
        owner = data.get("owner")
        repo = data.get("repo")
        res = gitBot(owner, repo, query)

    elif type_ == "file":
        uploaded_file = request.files.get("file")
        if not uploaded_file:
            return jsonify({"error": "No file uploaded"}), 400

        # ✅ Ensure the uploads directory exists
        os.makedirs("uploads", exist_ok=True)

        file_path = os.path.join("uploads", uploaded_file.filename)
        uploaded_file.save(file_path)

        # ✅ Pass as a list for consistency with your fileBot function
        res = fileBot([file_path], query)

    else:
        return jsonify({"error": "Invalid type"}), 400

    return jsonify({"response": res})


if __name__ == '__main__':
    app.run(debug=True)

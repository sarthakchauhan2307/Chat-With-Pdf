from flask import Flask, request, jsonify
from rag import load_rag_chain

app = Flask(__name__)

rag_chain = None

@app.route("/load", methods=["POST"])
def load_pdf():
    global rag_chain
    data = request.json
    chunks = data.get("chunks")

    if not chunks:
        return jsonify({"error": "No chunks provided"}), 400

    rag_chain = load_rag_chain(chunks)
    return jsonify({"message": "PDF loaded successfully"})


@app.route("/ask", methods=["POST"])
def ask():
    global rag_chain

    if rag_chain is None:
        return jsonify({"answer": "Please upload a PDF first"})

    question = request.json.get("question")
    answer = rag_chain.invoke(question)

    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)
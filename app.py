from flask import Flask, request, jsonify, redirect
from flasgger import Swagger

from mcps.local_mcp import fetch_local_person
from mcps.browser_mcp import fetch_celebrity_text
from agent.llm_client import extract_from_context, ask_directly

app = Flask(__name__)
swagger = Swagger(app)


# Home Route
@app.route("/")
def home():
    return jsonify({
        "message": "MCP Hobby Agent API Running"
    })


# Main API
@app.route("/get-hobbies", methods=["POST"])
def get_hobbies():

    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "error": "Invalid JSON body"
            }), 400

        name = data.get("name", "").strip()

        if not name:
            return jsonify({
                "error": "Name is required"
            }), 400

        # Local MCP
        context = fetch_local_person(name)

        if context:
            hobbies = extract_from_context(context)

            return jsonify({
                "name": name,
                "source": "Local MCP",
                "hobbies": hobbies
            })

        # Browser MCP
        context = fetch_celebrity_text(name)

        if context:
            hobbies = extract_from_context(context)

            return jsonify({
                "name": name,
                "source": "Browser MCP",
                "hobbies": hobbies
            })

        # Direct LLM
        hobbies = ask_directly(name)

        return jsonify({
            "name": name,
            "source": "LLM Direct",
            "hobbies": hobbies
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
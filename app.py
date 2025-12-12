from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# Load problems
with open("problems.json", "r") as f:
    PROBLEMS = json.load(f)

@app.route("/")
def home():
    return render_template("index.html", problems=PROBLEMS)

@app.route("/problem/<int:pid>")
def problem_page(pid):
    problem = next((p for p in PROBLEMS if p["id"] == pid), None)
    if not problem:
        return "Problem not found", 404
    return render_template("problem.html", problem=problem)

@app.route("/submit", methods=["POST"])
def submit_code():
    data = request.get_json()
    user_code = data.get("code")
    problem_id = int(data.get("problem_id"))
    problem = next((p for p in PROBLEMS if p["id"] == problem_id), None)

    if not problem:
        return jsonify({"result": "Problem not found"})

    try:
        namespace = {}
        exec(user_code, namespace)
        func = namespace.get(problem["function_name"])
        if not func:
            return jsonify({"result": "Function name mismatch!"})
        
        output = func(problem["test_input"])
        if output == problem["expected_output"]:
            return jsonify({"result": "✅ Correct Solution!"})
        else:
            return jsonify({"result": f"❌ Wrong Output: Got {output}, Expected {problem['expected_output']}."})

    except Exception as e:
        return jsonify({"result": f"⚠️ Error: {str(e)}"})
@app.after_request
def add_header(response):
    response.headers['X-Frame-Options'] = 'ALLOWALL'
    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)



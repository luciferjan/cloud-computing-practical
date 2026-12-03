from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>

<head>
    <title>Simple Calculator</title>

    <style>
        body {
            font-family: Arial;
            text-align: center;
            margin-top: 50px;
        }

        form {
            display: inline-block;
            padding: 20px;
        }

        input, select, button {
            margin: 10px;
            padding: 8px;
            font-size: 16px;
        }
    </style>
</head>

<body>

    <h2>Network Calculator</h2>

    <form method="POST">

        <input
            type="number"
            step="any"
            name="num1"
            placeholder="First Number"
            required
        >

        <select name="operation">

            <option value="add">Addition +</option>
            <option value="subtract">Subtract -</option>
            <option value="multiply">Multiply ×</option>
            <option value="divide">Divide /</option>

        </select>

        <input
            type="number"
            step="any"
            name="num2"
            placeholder="Second Number"
            required
        >

        <button type="submit">Calculate</button>

    </form>

    {% if result is not none %}
        <h3>Result: {{ result }}</h3>
    {% endif %}

</body>

</html>
"""


@app.route("/", methods=["GET", "POST"])
def calculator():

    result = None

    if request.method == "POST":

        try:

            n1 = float(request.form["num1"])
            n2 = float(request.form["num2"])
            op = request.form["operation"]

            if op == "add":
                result = n1 + n2

            elif op == "subtract":
                result = n1 - n2

            elif op == "multiply":
                result = n1 * n2

            elif op == "divide":
                result = n1 / n2 if n2 != 0 else "Error: Division by Zero"

        except ValueError:

            result = "Invalid Input"

    return render_template_string(
        HTML_TEMPLATE,
        result=result
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
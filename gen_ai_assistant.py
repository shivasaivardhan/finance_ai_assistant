import google.generativeai as gemini
from flask import Flask, request, jsonify, render_template
import markdown
from dotenv import load_dotenv
import os, json
import pandas as pd

# Loading the gemini api key and configuring the gemini model
load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")
gemini.configure(api_key=gemini_api_key)
model = gemini.GenerativeModel("gemini-2.5-flash")
transactions_cache = None


# Method to generate the response from Gemini AI model
def ai_assistant(prompt):
    trx_data = process_csv()
    if '"error":' in trx_data:
        return trx_data;

    msg = "You are a helpful financial assistant.Here is my transactions data in JSON format:\n"
    instruct = "**Important instructions:** \n- Do NOT modify or summarize the 'Amount' values in each json object. \n- Preserve the exact numbers as given. \n- Only answer questions as follows.\n"
    total_prompt = msg + trx_data + "\n" + instruct + "Questions:" + "\n" + prompt
    #print(total_prompt)
    response = model.generate_content(total_prompt)
    return response.text


# Method to read and process transactions.csv file
def process_csv():
    global transactions_cache
    if transactions_cache is None:
        try:
            trx_data = pd.read_csv("transactions.csv", usecols=[1, 2, 3])
            transactions_cache = trx_data.to_json(orient='records', indent=2)
        except FileNotFoundError:
            return '{"error": "Transaction data file not found."}'
        except pd.errors.EmptyDataError:
            return '{"error": "Transaction data file is empty or corrupted."}'
        except Exception as e:
            return f'{{"error": "Unable to load transaction data: {str(e)}"}}'
    return transactions_cache


gen_ai_assistant = Flask(__name__)


@gen_ai_assistant.route("/api", methods=["GET"])
def method1():
    return jsonify(message="This is Gen AI powered Finance Assistant")


@gen_ai_assistant.route("/api/ai", methods=["GET", "POST"])
def method2():
    llm_resp, error_msg = None, None
    if request.method == "POST":
        ip_prompt = request.form.get("prompt")
        if not ip_prompt:
            error_msg = "Please enter your prompt."
        elif len(ip_prompt.split(" ")) > 50:
            error_msg = "The query is too long. Please shorten your query with in limit and try again"
        else:
            llm_resp = ai_assistant(ip_prompt)
            # Checking for any error  in the llm response
            if '"error":' in llm_resp:
                error_msg = json.loads(llm_resp)["error"]  # Safely parses the JSON string
                llm_resp = None
            else:
                llm_resp = markdown.markdown(llm_resp)
    return render_template("index.html", answer=llm_resp, error=error_msg)

if __name__ == "__main__":
    gen_ai_assistant.run(port=5001)

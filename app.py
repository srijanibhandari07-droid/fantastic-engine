from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

# Import your existing agent from main.py
from main import agent_executor

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Example symbols (you can import SYMBOL_MAP.keys() if needed)
SYMBOLS = [
    "RELIANCE",
    "TCS",
    "INFY",
    "HDFCBANK",
    "ICICIBANK",
]

STRATEGIES = list(range(1, 16))


@app.get("/", response_class=HTMLResponse)
async def home():
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Finance AI</title>
        <style>
            body {{
                background-color: white;
                color: black;
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
            }}
            .container {{
                width: 400px;
                border: 1px solid black;
                padding: 20px;
            }}
            h2 {{
                text-align: center;
            }}
            select, button {{
                width: 100%;
                padding: 10px;
                margin-top: 10px;
                border: 1px solid black;
                background-color: white;
                color: black;
            }}
            button:hover {{
                background-color: black;
                color: white;
                cursor: pointer;
            }}
            .response {{
                margin-top: 20px;
                padding: 10px;
                border-top: 1px solid black;
                white-space: pre-wrap;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Stock Analyzer</h2>
            <form method="post" action="/analyze">
                <label>Symbol</label>
                <select name="symbol">
                    {"".join([f"<option value='{s}'>{s}</option>" for s in SYMBOLS])}
                </select>

                <label>Strategy</label>
                <select name="strategy">
                    {"".join([f"<option value='{s}'>{s}</option>" for s in STRATEGIES])}
                </select>

                <button type="submit">Analyze</button>
            </form>
        </div>
    </body>
    </html>
    """


@app.post("/analyze", response_class=HTMLResponse)
async def analyze(symbol: str = Form(...), strategy: str = Form(...)):

    user_input = f"Analyze {symbol} using strategy {strategy}"

    try:
        response = agent_executor.invoke({
            "messages": [
                {"role": "user", "content": user_input}
            ]
        })

        output_text = response["messages"][-1].content

    except Exception as e:
        output_text = f"Error: {str(e)}"

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Result</title>
        <style>
            body {{
                background-color: white;
                color: black;
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
            }}
            .container {{
                width: 600px;
                border: 1px solid black;
                padding: 20px;
            }}
            button {{
                width: 100%;
                padding: 10px;
                margin-top: 20px;
                border: 1px solid black;
                background-color: white;
                color: black;
            }}
            button:hover {{
                background-color: black;
                color: white;
                cursor: pointer;
            }}
            .response {{
                margin-top: 20px;
                white-space: pre-wrap;
                border-top: 1px solid black;
                padding-top: 10px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Analysis Result</h2>
            <div class="response">{output_text}</div>
            <form action="/" method="get">
                <button type="submit">Back</button>
            </form>
        </div>
    </body>
    </html>
    """
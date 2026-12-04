AI Researcher

Move fast. Connect the data. Decode the market.




The Thesis

Financial markets generate massive amounts of signal every second, yet most people are still stuck manually stitching together spreadsheets, charts, and balance sheets.
AI Researcher was built to fix that. Instead of treating price action, technical indicators, and fundamental metrics as separate silos, this system connects them into a single AI reasoning layer. The goal is simple: make institutional-grade Indian equity research as fast and natural as sending a message.

Core Principles

• Connect Everything: Unifies historical time-series, technical indicators, fundamental ratios, and trading signals into one cohesive context window.
• Zero Bloat, High Velocity: Pure Python architecture designed to go from raw .csv ingestion to synthesized answers in seconds.
• Conversational by Default: You shouldn't need to write complex queries to test a thesis. Ask questions directly via chat.py and get data-backed responses.
• Built to Iterate: Modular codebase with an integrated Jupyter sandbox (test.ipynb) so new strategies can be tested and shipped immediately.

System Architecture

The pipeline is structured around three core layers: Ingestion, Synthesis, and Interaction.
text
┌─────────────────────────────────────────────────────────────────┐
│                        DATA LAYER (.csv)                        │
│  [Time-Series]   [Technical Analysis]   [Fundamentals]  [Signals]│
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                     CORE ENGINE (main.py)                       │
│         Parses market data • Computes context • Logs output     │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                CONVERSATIONAL AGENT (chat.py)                   │
│       Natural language reasoning • Multi-metric synthesis       │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                   APPLICATION UI (app.py)                       │
│              Interactive front-end research interface           │
└─────────────────────────────────────────────────────────────────┘
Use code with caution.

Repository Structure

bash
AI_Researcher-main/
├── app.py                          # Application entry point & interactive UI
├── chat.py                         # Conversational AI agent & prompt orchestration
├── main.py                         # Primary data pipeline & analytical engine
├── test.ipynb                      # Experimental notebook for backtesting & prototyping
├── requirements.txt                # Python package dependencies
├── response.txt                    # Logged AI inference outputs & diagnostics
├── .gitignore                      # Environment & cache exclusions
│
└── Datasets (Pre-Compiled Market Intelligence)
    ├── fundamental_data_reliance.csv
    ├── technical_analysis_[INFY | SBI | TCS | reliance].csv
    ├── signals_[INFY | SBI | TCS | reliance].csv
    └── time_series_[INFY | SBI | TCS | reliance].csv
Use code with caution.

Pre-Loaded Equity Coverage

Out of the box, the repository ships with structured datasets covering four major pillars of the Indian stock market:

Ticker	Company	Time-Series	Technicals	Signals	Fundamentals
RELIANCE
	Reliance Industries Ltd.	✅	✅	✅	✅
TCS
	Tata Consultancy Services	✅	✅	✅	—
INFY
	Infosys Ltd.	✅	✅	✅	—
SBIN
	State Bank of India	✅	✅	✅	—


Quickstart


1. Clone the Repository

bash
git clone https://github.com/yourusername/AI_Researcher.git
cd AI_Researcher-main
Use code with caution.

2. Set Up Your Environment

Ensure you have Python 3.13+ installed, then spin up a virtual environment:
bash
python -m venv venv

# Activate on macOS / Linux
source venv/bin/activate

# Activate on Windows
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
Use code with caution.

3. Configure Environment Variables

If your chat.py or main.py connects to an external LLM or market data API, export your keys before running:
bash
export API_KEY="your_api_key_here"
Use code with caution.

4. Run the System

Execute the backend analytical pipeline or launch the interactive research app:
bash
# Run the core data & signal processing engine
python main.py

# Launch the interactive application
python app.py
Use code with caution.

Example Queries

Once the interface is running, you can interrogate the datasets in plain English:
• "Compare the recent technical momentum of TCS and INFY based on the signal logs."
• "Summarize Reliance's fundamental strength alongside its current price trend."
• "Which stock among SBI, TCS, and Infosys currently shows the strongest buy signals?"

Roadmap: What We're Building Next

• Phase 1 — Full Fundamental Parity: Expand fundamental balance-sheet datasets across TCS, INFY, and SBIN to match RELIANCE.
• Phase 2 — Live Market Streams: Replace static CSV snapshots with automated real-time NSE/BSE API feeds.
• Phase 3 — Multi-Agent Portfolio Mode: Enable cross-ticker correlation analysis and automated risk-adjusted portfolio simulations.
• Phase 4 — Custom Ticker Ingestion: Allow users to drop any NSE symbol and auto-generate all four data layers on the fly.

Contributing

The best products are built by communities of builders. If you want to add new technical indicators, optimize prompt latency in chat.py, or expand ticker coverage:
1. Fork the repository.
2. Create a feature branch (git checkout -b feature/new-indicator).
3. Test your changes in test.ipynb.
4. Commit and open a Pull Request.

Disclaimer

This project is built strictly for quantitative research, software engineering, and educational exploration. Nothing generated by this codebase constitutes registered financial or investment advice.

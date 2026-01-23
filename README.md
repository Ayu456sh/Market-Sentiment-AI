# MarketSentimentAI

## Project Overview
MarketSentimentAI is a Big Data pipeline designed to perform real-time sentiment analysis on US stock market trends. The project aggregates data from social media (Twitter) and stock exchanges (NYSE, NASDAQ) to identify correlations between public sentiment and stock price fluctuations.

This platform allows users to:
- **Monitor Trending Stocks:** Visualize top-mentioned stocks in real-time.
- **Analyze Sentiment:** Understand whether public opinion is positive or negative towards specific stocks.
- **View Historical Data:** Track mention counts and sentiment over time.
- **Correlate Data:** Compare stock price movements with social media activity to find potential predictive patterns.

---

## Technical Architecture
This project is built using the **Lambda Architecture** design pattern to handle both real-time streaming and historical batch processing efficiently.

### 1. Data Ingestion Layer
- **Sources:**
  - **Twitter Data:** Streamed using the Twitter Streaming API to capture real-time public discussion.
  - **Stock Data:** Fetched from financial APIs to get near-real-time stock prices (Open, High, Low, Close, Volume).
- **Transport:** **Apache Kafka** is used as the message broker to handle high-throughput data ingestion, separating the producers (APIs) from the consumers (processing layers).

### 2. Batch Layer (Historical Analysis)
- **Technology:** **Apache Spark** (Scala).
- **Function:** Processes the entire dataset stored in the master dataset (HDFS/S3) to provide accurate, comprehensive views of historical trends.
- **Jobs:** Scheduled periodically (using flow schedulers like **Azkaban**) to compute:
  - Long-term sentiment trends.
  - Historical volatility and volume analysis.
  - Aggregated top trending stocks per day/week/month.

### 3. Speed Layer (Real-Time Analysis)
- **Technology:** **Spark Streaming**.
- **Function:** Complements the batch layer by processing live data streams to provide low-latency updates.
- **Incremental Algorithms:** Uses stateful operations (`updateStateByKey`) to maintain running counts and trends for the current window (e.g., last 10 minutes or current hour) before the batch layer runs.

### 4. Serving Layer
- **Database:** **Apache Cassandra**.
- **Reasoning:** Chosen for its excellent write performance and ability to handle time-series data efficiently. The serving layer stores merged views from both the Batch and Speed layers, optimized for fast read queries by the frontend.
- **Data Modeling:** Tables are explicitly modeled for specific query patterns (e.g., partitioned by stock ticker, ordered by timestamp) to ensure sub-millisecond response times.

### 5. Frontend & Visualization
- **Framework:** **Flask** (Python) serves the web application.
- **UI/UX:** **Bootstrap** for responsive design.
- **Visualization:** **HighStock** and **Google Charts** are used to render interactive financial charts and real-time data dashboards.

---

## Key Features for Data Engineering
This project demonstrates core Data Engineering competencies:
- **ETL Pipelining:** Extracting data from APIs, transforming it via Spark, and loading it into Cassandra.
- **Streaming vs. Batch:** Implementing Lambda components to balance latency and accuracy.
- **NoSQL Data Modeling:** Designing Cassandra schemas for time-series performance.
- **Distributed Computing:** Utilizing Spark for scalable data processing.

---

## How to Run (Local Demo)
The current version includes a local demonstration mode that mocks the connections for easier testing and presentation purposes.

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Server:**
   ```bash
   python Flask/runServer.py
   ```

3. **View the Dashboard:**
   Open your browser and navigate to `http://localhost:5000`.

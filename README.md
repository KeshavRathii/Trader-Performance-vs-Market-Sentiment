
##  Objective
Analyze how **market sentiment (Fear vs Greed)** relates to **trader behavior and performance** on Hyperliquid, and uncover patterns that can inform **smarter trading strategies**.

---

##  Datasets
This project uses two datasets:

### 1. Bitcoin Market Sentiment (Fear & Greed Index)
- Columns: `date`, `classification`
- Granularity: Daily
- Indicates overall market sentiment

### 2. Hyperliquid Historical Trader Data
- Trade-level data including:
  - Account
  - Side (BUY / SELL)
  - Size (USD)
  - Closed PnL
  - Timestamp

---

## Part A — Data Preparation

### Data Overview

| Dataset | Rows | Columns |
|------|------|------|
| Sentiment | ~2.6K | 4 |
| Trades | ~2.1L | 16 |

- No major missing values
- No duplicate records
- Data quality suitable for analysis

### Timestamp Alignment
- Converted all timestamps to `datetime`
- Aligned both datasets at **daily granularity**
- Merged using inner join on `date`

### Key Metrics Created
- Daily PnL per trader
- Win rate per trader
- Average trade size
- Leverage Distribution (Proxy via Position Size)
- Number of Trades Per Day
- Trade frequency (per day)
- Leverage proxy (trade size)
- Long / Short ratio
- Drawdown proxy (absolute negative PnL)

---

## Part B — Analysis & Insights

### Does performance differ between Fear vs Greed days?

**Findings:**
- Greed days show **higher average PnL**
- Greed also leads to **higher drawdowns**
- Fear days show **lower win rates and profitability**

*Interpretation:*  
Greed encourages risk-taking, increasing both profits and losses. Fear leads to cautious or panic-driven trading behavior.

---

### Do traders change behavior based on sentiment?

**Observed patterns:**
- Trade frequency increases during Greed
- Average trade size (leverage proxy) increases during Greed
- Strong long bias during Greed
- Reduced activity during Fear

*Interpretation:*  
Market sentiment directly impacts trader aggressiveness and directional bias.

---

### Trader Segmentation

#### Segment 1: High vs Low Leverage Traders
- High-leverage traders exhibit **higher volatility and drawdowns**

#### Segment 2: Frequent vs Infrequent Traders
- Frequent traders tend to **overtrade during Greed**

#### Segment 3: Consistent vs Inconsistent Traders
- Consistent traders maintain **stable performance across sentiments**

---

## Key Insights (Evidence-Backed)

1. **Greed increases profitability but amplifies risk**
2. **Trade frequency and position size rise during Greed**
3. **Consistent, low-leverage traders outperform across sentiment regimes**

(All insights supported by tables and visualizations in the notebook.)

---

## Part C — Actionable Strategy Recommendations

### Strategy 1: Sentiment-Adaptive Risk Control
**Rule of Thumb:**  
> During Greed days, reduce leverage and cap position sizes for high-leverage traders.

**Rationale:**
- Greed correlates with overconfidence
- High drawdowns observed among aggressive traders

**Implementation Ideas:**
- Apply leverage caps when sentiment is Greed
- Enforce tighter stop-loss rules

---

### Strategy 2: Selective Aggression During Fear
**Rule of Thumb:**  
> During Fear days, allow increased trade frequency only for consistent, low-leverage traders.

**Rationale:**
- Fear reduces overall participation
- Disciplined traders maintain stable returns

**Implementation Ideas:**
- Increase allocation limits for consistent traders
- Restrict aggressive trading for inconsistent traders

---

## Bonus (Optional)

### Predictive Modeling
- Built a simple model to predict **next-day profitability bucket**
- Features used:
  - Sentiment score
  - Trade frequency
  - Average trade size
- Focused on interpretability rather than complexity

### Trader Clustering
- Clustered traders into behavioral archetypes:
  - Conservative & consistent
  - Aggressive & volatile
  - High-frequency traders
- Enables segment-specific risk management

### Dashboard
- Lightweight **Streamlit dashboard** for interactive exploration
- Visualizes sentiment, PnL, trade size, and directional bias

---

## Conclusion
Market sentiment significantly influences trader behavior and performance.  
Greed drives higher returns but increases risk, while Fear reduces activity and win rates.  
Sentiment-aware, segment-specific strategies can improve risk-adjusted performance.

---

## How to Run

```bash
pip install -r requirements.txt
jupyter notebook

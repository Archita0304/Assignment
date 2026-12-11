
# Data Analysis Assignment

A Python-based assignment covering order data analysis, sentiment evaluation, and graph modelling.

## Project Structure

```text
Assignment/
│
├── part-A_solution.py
├── part-B_solution.py
└── README.md
```

## Prerequisites

- Python 3
- Pandas
- NetworkX

Install the dependencies:

```bash
python -m pip install pandas networkx
```

---

## Part A – Order Data Analysis

**Script:** `part-A_solution.py`

### Approach

- Load order records into a Pandas DataFrame.
- Standardize product and category names.
- Handle missing categories using existing product-category information.
- Store the cleaned data in an in-memory SQLite database.
- Use SQL queries to calculate category-wise revenue and find the top-selling products by quantity.

### Results

**Revenue by Category**

| Category | Revenue |
|---|---:|
| Fitness | 105.00 |
| Electronics | 100.00 |
| Home | 25.00 |

**Top 2 Products by Quantity**

| Product | Quantity |
|---|---:|
| Yoga Mat | 7 |
| Wireless Mouse | 5 |

### Run

```bash
python part-A_solution.py
```

---

## Part B – Sentiment Analysis & Graph Modelling

**Script:** `part-B_solution.py`

### 1. Sentiment Evaluation

Compared LLM-generated sentiment labels against the reference labels using Pandas.

**Results:** 2 correct predictions out of 4.

<blockquote>
**Accuracy: 50%**
</blockquote>

**Observations**

- The battery review was incorrectly classified as positive instead of mixed.
- The "It's okay, nothing special" review was classified as positive instead of neutral.
- Both errors indicate a tendency towards positive classification in these examples.
- A larger labelled dataset would be needed for a more reliable evaluation.

**Borderline cases:** The battery review contains both positive and negative feedback, making mixed the appropriate label. The second review expresses mild or no strong sentiment, making neutral more suitable.

### 2. Graph Modelling

Used NetworkX to create a directed graph representing customers, products, categories, and reviews.

**Relationships**

- Customer → Product (`purchased`)
- Product → Category (`belongsTo`)
- Review → Customer (`Review`)

**Query Logic**

1. Identify customers associated with at least one negative review.
2. Retrieve all products purchased by those customers.
3. Return the distinct products.

**Results**

| Customers | Products Purchased |
|---|---|
| Aman | Lamp |
| Priya | AC |
| Neetu | Dryer |

### Run

```bash
python part-B_solution.py
```

---

## Technologies Used

- **Python** – Core programming language
- **Pandas** – Data cleaning and sentiment evaluation
- **SQLite** – SQL-based data analysis
- **NetworkX** – Graph creation and traversal

---

## Conclusion

The assignment demonstrates practical use of Python for data preprocessing, SQL-based aggregation, sentiment evaluation, and graph-based relationship analysis.

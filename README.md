# Data Analysis Assignment

This assignment contains two standalone Python scripts covering order-data cleanup, sentiment evaluation, and a simple graph model.

## Requirements

- Python 3
- pandas
- networkx

Install the dependencies with:

```bash
python -m pip install pandas networkx
```

## Part A: Order Data

Run:

```bash
python part-A_solution.py
```

The script normalizes product and category names to lowercase, fills the missing category using the category associated with the same product elsewhere in the data, and loads the cleaned records into an in-memory SQLite database. SQL queries then calculate revenue by category and find the two products with the highest total quantity.

With the included sample data, the results are:

- Revenue by category: fitness — 105.00; electronics — 100.00; home — 25.00.
- Top products by quantity: yoga mat — 7; wireless mouse — 5.

## Part B: Sentiment and Graph Model

Run:

```bash
python part-B_solution.py
```

The first section compares the LLM sentiment labels with the reference labels and reports accuracy. The sample achieves **50.00% accuracy** (2 of 4 labels match). The “Works fine but the battery died in a week” review is borderline because it contains both positive and negative evidence; its reference label is mixed, while the model predicts positive. 

“It's okay, nothing special” may also be interpreted as neutral or mildly negative, but the reference is neutral and the model predicts positive.

The second section builds a directed NetworkX graph with customer-to-product `purchased` edges, product-to-category `belongsTo` edges, and review-to-customer `Review` edges. It finds customers connected to a negative review and lists the products they purchased. In the included graph, those customers are Aman, Priya, and Neetu, and their products are Lamp, AC, and Dryer.

## Files

- `part-A_solution.py` — order-data cleaning and SQL aggregations.
- `part-B_solution.py` — sentiment accuracy calculation and graph query.

#1. Evaluate: Below are LLM-generated sentiment labels for reviews vs. the reference label.
# Score accuracy and discuss any cases that are ambiguous/borderline.
#--------------------------------------------------------------------------------------------
# o "Works fine but the battery died in a week." — Reference: mixed — LLM: positive
# o "Exactly what I needed, five stars!" — Reference: positive — LLM: positive
# o "Arrived broken, waste of money." — Reference: negative — LLM: negative
# o "It's okay, nothing special." — Reference: neutral — LLM: positive
#--------------------------------------------------------------------------------------------

import pandas as pd

data ={ "review":[ "Works fine but the battery died in a week.",
        "Exactly what I needed, five stars!",
        "Arrived broken, waste of money.",
        "It's okay, nothing special."],
        "ref": ["mixed", "pos", "neg", "neutral"],
        "LLM": ["pos", "pos", "neg", "pos"]}

df = pd.DataFrame(data)
df["correct"] = df["ref"] == df["LLM"]

acc= df["correct"].mean() * 100
print("Sentiment Evaluation: ")

print(df.to_string(index=False))
print(f"Accuracy: {acc:.2f}%")


#2. Model as a graph: Build a graph with edges like Customer —purchased→ Product —belongsTo→ Category. 
# Write a query that finds all products purchased by customers who left at least one negative review.

print("\n -------------------- GRAPH MODEL --------------------")
import networkx as nx
G = nx.DiGraph()

G.add_node("R1", review="negative")
G.add_node("R2", review="positive")

G.add_edge("Aman","Lamp", relation="purchased")
G.add_edge("Priya","AC", relation="purchased")
G.add_edge("Krish","Flowers", relation="purchased")
G.add_edge("Neetu","Dryer", relation="purchased")
G.add_edge("Lucky","Flowers", relation="purchased")


G.add_edge("Lamp","Home", relation="belongsTo")
G.add_edge("AC","Electronics", relation="belongsTo")    
G.add_edge("Flowers","Gifts", relation="belongsTo")
G.add_edge("Dryer","Home", relation="belongsTo")

G.add_edge("R1","Aman", relation="Review")
G.add_edge("R1","Priya", relation="Review") 
G.add_edge("R2","Krish", relation="Review")
G.add_edge("R1","Neetu", relation="Review")
G.add_edge("R2","Lucky", relation="Review")

neg_review = [ customer for review, customer, data in G.edges(data=True) 
              if data["relation"] == "Review"
              and G.nodes[review].get("review") == "negative"]

products = [ product for customer in neg_review
             for _, product, data in G.out_edges(customer, data=True) 
             if data["relation"] == "purchased"]

print("Customers with negative reviews: ", neg_review)
print("Products: ", products)  
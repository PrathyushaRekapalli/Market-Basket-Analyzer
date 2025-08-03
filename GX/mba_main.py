import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from mlxtend.frequent_patterns import fpgrowth, association_rules

def preprocess_data(df):

    # Group by 'InvoiceNo' and 'StockCode', summing up 'Quantity' for each group
    basket = df.groupby(['InvoiceNo', 'StockCode'])['Quantity'].sum().unstack().reset_index().fillna(0)
    
    # Convert to boolean type for better performance
    basket_encode = basket.astype(bool)
    basket_encode.set_index('InvoiceNo', inplace=True)
    
    return basket_encode

def get_item_similarity(basket_encode):
    # Calculate item-item similarity using cosine similarity
    item_similarity = cosine_similarity(basket_encode.T)
    item_similarity_df = pd.DataFrame(item_similarity, index=basket_encode.columns, columns=basket_encode.columns)
    return item_similarity_df

def get_recommendations(item, rules, item_similarity_df, items, min_lift=1, top_n=10):
    recommendations = []

    # Item-based collaborative filtering recommendations
    similar_items = item_similarity_df[item].sort_values(ascending=False).index[1:]
    recommendations.extend(similar_items[:top_n])

    # Association rule-based recommendations
    if 'lift' in rules.columns:
        rules = rules[rules['lift'] >= min_lift]
        consequents = rules[rules['antecedents'] == item]['consequents']
        recommendations.extend(consequents.explode().unique())

    # Popularity-based recommendations
    popular_items = [pop_item for pop_item in items if pop_item != item]
    recommendations.extend(popular_items[:top_n])

    return recommendations[:top_n]

def RecommendItems(CurItemOfInterest, CustomerID, Country, Time, strDate):
    # Load the data
    retail = pd.read_csv("OnlineRetail.csv")

    # Preprocess the data to get the basket_encode DataFrame
    basket_encode = preprocess_data(retail)

    # Calculate item-item similarity
    item_similarity_df = get_item_similarity(basket_encode)

    # Get frequent itemsets for the filtered basket
    frequent_itemsets = fpgrowth(basket_encode, min_support=0.1, use_colnames=True)

    # Generate association rules for the frequent itemsets
    rules_item = association_rules(frequent_itemsets, metric='lift', min_threshold=1)

    # Get top recommendations based on the association rules and item-based collaborative filtering
    items = retail['StockCode'].unique().tolist()
    recommendations = get_recommendations(CurItemOfInterest, rules_item, item_similarity_df, items)

    return recommendations

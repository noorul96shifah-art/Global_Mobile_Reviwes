WorkFlow

Data collection:
   Collect the data.

Data Preprocessing:
    Hand Null values.
    Manage duplicate values.
    Encode Categorical Data.
    Scaling Feature if Needed.
    Standardized numerical values using StandardScaler.

EDA:
    give better understanding.
    Relationship between input and output.

Feature Engineering:
    Create a  important new feature.
    Remove Unnecessary feature.
    Select Relevant feature for output.
    

K-Means Clustering:
    Similar mobiles belong to the same cluster.
    Reduces the search space.
    Improves recommendation quality.
    Makes recommendations faster.

Choosing the Number of Clusters:
    I used the Elbow Method.
    The Within-Cluster Sum of Squares (WCSS) was calculated for different values of K.
    The elbow point indicated the optimal number of clusters.
    Then I trained the K-Means model using that value.

Content-Based Recommendation:
 After clustering:
    User enters mobile preferences.
    User input is encoded.
    Features are scaled.
    Cosine Similarity is calculated.
    Top 20 similar mobiles are recommended.

Streamlit Application:
    The user enters:
       Price,
       Brand,
       Rating.
       
The application returns the Top 20 recommended smartphones with similarity scores.

    



from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def run_cluster(df, k=3):
    X = df[['ret_12m','vol','div_12m']].fillna(0)
    Xs = StandardScaler().fit_transform(X)
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    df['cluster'] = model.fit_predict(Xs)
    return df
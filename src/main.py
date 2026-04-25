from src.extract.fiis import get_prices
from src.extract.benchmarks import get_benchmarks
from src.transform.dividends import get_dividends
from src.transform.features import build_features
from src.ml.clustering import run_cluster
from src.portfolio.allocator import allocate
from src.load.database import save_df

prices = get_prices()
bench = get_benchmarks()
divs = get_dividends()
feats = build_features(prices, divs)
clusters = run_cluster(feats)
carteira = allocate(clusters, 'Moderado')

save_df(prices,'prices')
save_df(bench,'benchmarks')
save_df(divs,'dividends')
save_df(clusters,'features')
save_df(carteira,'portfolio')
print(carteira)
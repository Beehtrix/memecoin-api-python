# Memecoin API for Python

Python client for **[memecoinapi.com](https://memecoinapi.com)**: 88 endpoints for pump.fun and every memecoin launchpad, standard library only. New launches, bonding curves, graduations, holders, bundles, snipers, dev history, rug and honeypot checks, wallet PnL and trending coins, on Solana, Base, BNB Chain and 80 more chains.

<p>
  <a href="https://memecoinapi.com/keys"><b>Get an API key &rarr;</b></a> &middot; <a href="https://memecoinapi.com/endpoints/">All endpoints</a> &middot; <a href="https://github.com/blixtrade/memecoin-api">JavaScript SDK</a>
</p>

![license](https://img.shields.io/badge/license-MIT-green) ![python](https://img.shields.io/badge/python-3.9%2B-blue) ![deps](https://img.shields.io/badge/dependencies-0-brightgreen)

## Install

```bash
pip install git+https://github.com/blixtrade/memecoin-api-python
export MEMECOINAPI_KEY=c2a_your_key
```

## Use it

```python
from memecoin_api import MemecoinAPI

api = MemecoinAPI()   # reads MEMECOINAPI_KEY

launches = api.memecoin.launches(limit=10)["launches"]
mint = launches[0]["mint"]

safety = api.memecoin.safety(mint)            # 0-99 score + reasons
snipers = api.memecoin.first_buyers(mint, limit=20)
dev = api.memecoin.creator_trades(mint)       # did the dev sell?
holders = api.memecoin.holders_top(mint)
hot = api.memecoin.trending(window="1h", chain="solana")
prices = api.memecoin.prices(mints=[mint])
```

Every method returns the endpoint's `data` as a dict. Errors raise `MemecoinAPIError` with `status` and `code`. Method names match the [endpoint list](https://memecoinapi.com/endpoints/) with dashes as underscores.

## Works with

pandas, Jupyter, trading bots, Telegram and Discord bots, Django, FastAPI. No requests, no aiohttp: just the standard library.

## More tools on the same API

- [memecoin-api](https://github.com/blixtrade/memecoin-api)
- [pumpfun-new-tokens](https://github.com/blixtrade/pumpfun-new-tokens)
- [memecoin-safety-score](https://github.com/blixtrade/memecoin-safety-score)
- [pumpfun-bonding-curve](https://github.com/blixtrade/pumpfun-bonding-curve)
- [memecoin-bundle-checker](https://github.com/blixtrade/memecoin-bundle-checker)
- [pumpfun-sniper-checker](https://github.com/blixtrade/pumpfun-sniper-checker)
- [pumpfun-dev-checker](https://github.com/blixtrade/pumpfun-dev-checker)
- [memecoin-trending](https://github.com/blixtrade/memecoin-trending)
- [memecoin-holders](https://github.com/blixtrade/memecoin-holders)
- [memecoin-honeypot-checker](https://github.com/blixtrade/memecoin-honeypot-checker)
- [pumpfun-graduation-tracker](https://github.com/blixtrade/pumpfun-graduation-tracker)
- [pumpfun-stream](https://github.com/blixtrade/pumpfun-stream)
- [memecoin-wallet-pnl](https://github.com/blixtrade/memecoin-wallet-pnl)
- [memecoin-price](https://github.com/blixtrade/memecoin-price)
- [pumpfun-creator-fees](https://github.com/blixtrade/pumpfun-creator-fees)
- [memecoin-launchpad-tracker](https://github.com/blixtrade/memecoin-launchpad-tracker)

## License

MIT. Not affiliated with pump.fun or any launchpad named here. Nothing here is financial advice.

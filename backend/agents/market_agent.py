
from services.mandi_api import fetch_mandi_prices, summarize_prices


def get_market(commodity, state=None, district=None, market=None):

    r = fetch_mandi_prices(
        commodity,
        state,
        district,
        market
    )

    if not r:
        return {
            'commodity': commodity,
            'state': state,
            'district': district,
            'market': market,
            'records_found': 0,
            'message': 'No mandi price records found for the supplied filters.',
            'source': 'Telangana Mandi CSV Dataset'
        }

    x = summarize_prices(r)

    x['source'] = 'Telangana Mandi CSV Dataset'
    x['data_type'] = 'daily wholesale mandi price'

    return x
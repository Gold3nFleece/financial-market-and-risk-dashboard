import yfinance as yf
from datetime import datetime
from dateutil.relativedelta import relativedelta

symbol = "SPY"


def getData(symbol: str = "SPY", months: int = 12) :
    currentTimeDate = datetime.now()
    startTimeDate = currentTimeDate - relativedelta(months=months)
    return yf.download(symbol, start=startTimeDate,end=currentTimeDate)
# pip install tenacity
from tenacity import retry, wait_exponential, stop_after_attempt

@retry(wait=wait_exponential(multiplier=1, min=1, max=8), stop=stop_after_attempt(3))
def ccxt_call_with_retry(fn, *args, **kwargs):
    return fn(*args, **kwargs)

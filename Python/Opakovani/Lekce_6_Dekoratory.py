import time
import functools
from typing import Callable, Any

def zmer_cas(func: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        vysledek = func(*args, **kwargs)
        konec = time.perf_counter()

        trvani = konec - start
        print(f"Funkce {func.__name__} trvala {trvani:.4f} s")

        return vysledek
    return wrapper

@zmer_cas
def soucet_do_n(n: int) -> int:
    soucet = 0
    for i in range(n+1):
        soucet += i

    return soucet

print(soucet_do_n(5555))
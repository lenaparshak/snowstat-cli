'Декораторы проекта SnowStat: логирование, счётчик, кэш и таймер.'
import functools
import logging
import time

logger = logging.getLogger(__name__)

def log_calls(func):
    '"Логирует вызовы обёрнутой функции.'
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug('Вызов %s(args=%r, kwargs=%r)', func.__name__, args, kwargs)
        return func(*args, **kwargs)
    return wrapper

def count_calls(func):
    'Считает количество вызовов функции в атрибуте wrapper.calls.'
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

def cache_result(func):
    'Кэширует результат функции по аргументам (новый декоратор).'
    cache = {}

    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    wrapper.cache = cache
    return wrapper

def measure_time(func):
    'Измеряет время выполнения функции и логирует его.'
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        logger.debug('Функция %s выполнена за %.6f сек.', func.__name__, elapsed)
        return result
    return wrapper
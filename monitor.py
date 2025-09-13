from datetime import datetime

def monitor(func):
    def wrapper(*args, **kwargs):
        start = datetime.now()
        status = "OK"
        print("[MONITOR] start:", start)
        print("[MONITOR] func:", func.__name__)
        print("[MONITOR] args:", args, kwargs)
        try:
            result = func(*args, **kwargs)
            return result
        except Exception as e:
            status = "ERROR"
            print("[MONITOR] error:", e)
            raise
        finally:
            print("[MONITOR] end:", datetime.now())
            print("[MONITOR] status:", status)
            print("-" * 40)
    return wrapper

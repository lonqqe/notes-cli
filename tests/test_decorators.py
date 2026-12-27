from notes_cli.decorators import log_calls, count_calls, measure_time

def test_count_calls():
    @count_calls
    def f(x): return x+1
    assert f(1)==2 and f(2)==3 and f.calls==2
def test_log_calls_preserves_metadata():
    @log_calls
    def sample(): "doc"; return 1
    assert sample.__name__ == "sample" and sample.__doc__ == "doc" and sample()==1
def test_measure_time():
    @measure_time
    def f(): return "ok"
    assert f()=="ok" and f.last_duration >= 0

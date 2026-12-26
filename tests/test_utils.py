import subprocess
import sys

from gitfame import _utils


def test_fext():
    """Test detection of file extensions"""
    assert (_utils.fext('foo/bar.baz') == 'baz')
    assert (_utils.fext('foo/.baz') == 'baz')
    assert (_utils.fext('foo/bar') == '')


def test_integer_stats():
    """Test integer representations"""
    assert (_utils.int_float_len(range(10)) == 10)
    assert (_utils.int_float_len('90 foo') == 6)
    assert (_utils.int_float_len('90') == 90)
    assert (_utils.int_float_len(1.5) == 1.5)


def test_print():
    """Test printing of unicode"""
    _utils.print_unicode("\x81")


def test_check_output_streaming():
    """Preserve line endings, decode split multi-byte chars, replace invalid bytes"""
    res = _utils.check_output([
        sys.executable, '-c', "import sys; w = sys.stdout.buffer.write;"
        "w(b'a\\r\\nb\\rc\\nd\\xff'); w(b'x' * 32767); w(b'\\xc3\\xa9\\n')"])
    assert res == 'a\r\nb\rc\nd\ufffd' + 'x'*32767 + 'é\n'
    # `stderr=STDOUT, stderr=PIPE` use `communicate()` fallback
    child = ("import sys; sys.stderr.buffer.write(b'e\\n'); sys.stderr.buffer.flush();"
             "sys.stdout.buffer.write(b'o\\n'); sys.stdout.buffer.flush()")
    assert _utils.check_output([sys.executable, '-c', child], stderr=subprocess.STDOUT) == 'e\no\n'
    assert _utils.check_output([sys.executable, '-c', child], stderr=subprocess.PIPE) == 'o\n'

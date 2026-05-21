import pytest
from test_util.pdfs import Pdfs


@pytest.fixture
def make_pdfs():
    processes = []

    def _make_pdfs(number_1, number_2):
        p = Pdfs(number_1, number_2)
        p.start()
        assert p.process is not None, "Process failed to start"
        assert p.process.stdout is not None, "stdout is not a pipe"
        processes.append(p)
        return p

    yield _make_pdfs
    for p in processes:
        p.stop()


def test_output(make_pdfs):
    def get_text(number_1, number_2):
        return make_pdfs(number_1, number_2).process.stdout.readline().rstrip()

    assert get_text("0", "0") == '{"value":1}'
    assert get_text("1", "2") == '{"value":2}'
    assert get_text("4", "5") == '{"value":29}'

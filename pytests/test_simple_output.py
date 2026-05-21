from test_util.pdfs import Pdfs


def test_output():
    p = Pdfs("4", "5")
    p.start()
    assert p.process is not None, "Process failed to start"
    assert p.process.stdout is not None, "stdout is not a pipe"

    line = p.process.stdout.readline()

    try:
        assert line.rstrip() == '{"value":29}'
    finally:
        p.stop()

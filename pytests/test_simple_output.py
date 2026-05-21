from test_util.pdfs import Pdfs


def test_output():
    p = Pdfs("4", "5")
    p.start()
    if p.process is not None and p.process.stdout is not None:
        line = p.process.stdout.readline()
        assert line.rstrip() == '{"value":29}'
    else:
        assert False, "Process or stdout is None"
    p.stop()

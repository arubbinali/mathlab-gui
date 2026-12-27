import io
import math
import random
import sys
import time
from decimal import Decimal
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mathlab import equations, notes, storage, students, timer  # noqa: E402
from mathlab.calculate import Wrong, show, work_out  # noqa: E402


class Kept:
    """A store without a file."""

    def __init__(self, **first):
        self.held = first

    def get(self, name, other=None):
        return self.held.get(name, other)

    def put(self, **values):
        self.held.update(values)


# The calculator

@pytest.mark.parametrize("text, value", [
    ("1/3 + 1/6", F(1, 2)), ("0.1 + 0.2", F(3, 10)), ("200 + 10%", F(220)), ("200 − 10% − 5%", F(171)), ("10% + 5%", F(3, 20)), ("50% × 80", F(40)),
    ("(1+2)(3+4)", F(21)), ("2(3+4", F(14)), ("−2^2", F(-4)), ("(−2)²", F(4)), ("2^-3", F(1, 8)), ("2^3^2", F(512)), ("2**3", F(8)), ("10!", F(3628800)), ("170!/169!", F(170)),
    ("√2 × √2", F(2)), ("√16 + ∛27", F(7)), ("8^(1/3)", F(2)), ("(-8)^(1/3)", F(-2)), ("2^(1/2) − √2", F(0)), ("sin(30°)", F(1, 2)), ("cos(π/3)", F(1, 2)), ("sin 2π", F(0)), ("tan(45°)", F(1)),
    ("log(1000)", F(3)), ("ln(e)", F(1)), ("ln e^5", F(5)), ("1,234.5 × 2", F(2469)), ("5 x 6", F(30)), ("7 mod 3", F(1)), ("2e3", F(2000)), ("Ans + 1", F(6)), ("1/3 × 3", F(1)), ("abs(−3)", F(3)), ("0^0", F(1)),
])
def test_exact(text, value):
    found = work_out(text, F(5))
    assert found == value and isinstance(found, F)


@pytest.mark.parametrize("text, value", [("√2", math.sqrt(2)), ("2π", 2 * math.pi), ("2e", 2 * math.e), ("e^1.5", math.exp(1.5)), ("sin(1)", math.sin(1)), ("cos(100)", math.cos(100)), ("tan(2)", math.tan(2)), ("asin(0.3)", math.asin(0.3)), ("acos(−0.3)", math.acos(-0.3)), ("atan(5)", math.atan(5)), ("ln(10)", math.log(10)), ("log(2)", math.log10(2)), ("2^0.3", 2 ** 0.3), ("exp(-2)", math.exp(-2)), ("sin(123456789)", math.sin(123456789))])
def test_near(text, value):
    assert float(work_out(text)) == pytest.approx(value, rel=1e-14)


@pytest.mark.parametrize("text, message, spot, open_", [
    ("1/0", "zero", (2, 3), False), ("5 ÷ (2−2)", "zero", (4, 9), False), ("2+", "missing after +", (1, 2), True), ("", "Nothing", (0, 0), True), ("2+3)", "never opened", (3, 4), False), ("√(−1)", "negative", (0, 5), False),
    ("ln(0)", "above zero", (0, 5), False), ("tan(90°)", "no tan", (0, 8), False), ("foo(2)", "not known", (0, 3), False), ("sq", "not known", (0, 2), True), ("1.2.3", "one point", (0, 4), False), ("1,5", "point for decimals", (1, 2), False),
    ("3 4", "sign missing", (0, 3), False), ("()", "between the brackets", (1, 2), False), ("9^9^9^9", "too large", (2, 7), False), ("2.5!", "factorial", (0, 4), False), ("Ans", "no answer", (0, 3), False), ("2 & 3", "means nothing", (2, 3), False), ("__import__('os')", "means nothing", (0, 1), False),
])
def test_wrong(text, message, spot, open_):
    with pytest.raises(Wrong) as wrong:
        work_out(text)
    assert message in wrong.value.message and (wrong.value.start, wrong.value.end) == spot and wrong.value.open == open_


def test_showing():
    def seen(text):
        one = show(work_out(text))
        return one["text"], one["power"], one["exact"], one["fraction"]

    assert seen("1/7") == ("0.142857142857143", None, False, ["", "1", "7"]) and seen("−3/4") == ("−0.75", None, True, ["−", "3", "4"])
    assert seen("10^20") == ("100,000,000,000,000,000,000", None, True, None) and seen("10^30") == ("1", 30, True, None) and seen("2^100")[:2] == ("1.26765060022823", 30)
    assert seen("√2") == ("1.4142135623731", None, False, None) and seen("1/10^9") == ("1", -9, True, None)
    # What is shown can be typed in again and is the same.
    for text in ("1/7", "−5/3", "2^90", "√2", "1/10^12", "123456.789", "−√3", "10^15+0.5"):
        value = work_out(text)
        again = work_out(show(value)["plain"])
        assert abs(Decimal(value.numerator) / value.denominator - Decimal(again.numerator) / again.denominator if isinstance(value, F) else value - (again if isinstance(again, Decimal) else Decimal(again.numerator) / again.denominator)) <= abs(Decimal(float(value))) * Decimal("1e-14")


def test_nothing_takes_long():
    for text in ("9^9^9", "9999999999^99999", "2^100000", "10000!", "5^(1/997)", "(" * 300 + "1", "-" * 1900 + "1", "2" + "^2" * 900, "√" * 900 + "2", "sin(10^39)", "1" * 1900, "2^-90000", "1.0000001^9999999"):
        start = time.perf_counter()
        try:
            show(work_out(text))
        except Wrong:
            pass
        assert time.perf_counter() - start < 0.6, text


def test_random_text_never_breaks_it():
    random.seed(4)
    for _ in range(4000):
        text = "".join(random.choice("0123456789.,+-×÷^()%!°π√e²³ sincoslnA") for _ in range(random.randint(1, 14)))
        try:
            show(work_out(text, F(1, 3)))
        except Wrong as wrong:
            assert 0 <= wrong.start <= wrong.end <= len(text) + 1 and wrong.message


# Equations

def roots(*c):
    return equations.solve([F(one) for one in c])


def test_quadratic():
    one = roots(1, -1, -1)
    assert one["roots"][1]["math"] == [["frac", ["1", " + ", ["root", ["5"]]], ["2"]]] and one["roots"][1]["near"] == ["1.618034"] and one["kind"] == "Two real roots"
    assert [r["near"] or r["math"] for r in roots(1, 2, 5)["roots"]] == [["−1", " + ", "2", "i"], ["−1", " − ", "2", "i"]]
    twice = roots(4, 4, 1)
    assert twice["roots"][0]["times"] == 2 and twice["kind"] == "One real root, twice"
    assert roots("1/2", 0, -3)["roots"][1]["math"] == [["root", ["6"]]] and roots(1, 0, 4)["roots"][0]["math"] == ["2", "i"]


def test_without_a_leading_one():
    one = roots(0, 2, -3)
    assert one["degree"] == 1 and "linear" in one["note"] and one["roots"][0]["re"] == 1.5
    assert roots(0, 0, 0)["kind"] == "Every number is a solution" and roots(0, 0, 4)["kind"] == "No number is a solution"
    assert roots(0, 1, 0, -4)["degree"] == 2 and roots(0, 0, 0, 1, 2)["degree"] == 1


def test_higher():
    assert [r["re"] for r in roots(1, -6, 11, -6)["roots"]] == [1, 2, 3]
    assert roots(1, 0, 0, -2)["kind"] == "One real root and two complex" and roots(1, 0, 0, -2)["roots"][0]["re"] == pytest.approx(2 ** (1 / 3))
    assert roots(1, -4, 6, -4, 1)["kind"] == "One real root, four times"
    nested = roots(1, 0, -2, 0, -1)
    assert nested["roots"][1]["math"] == [["root", ["1", " + ", ["root", ["2"]]]]]
    # (x² + x + 1)(x² − 3x + 1)
    two = roots(1, -2, -1, -2, 1)
    assert "falls apart" in two["steps"][0]["say"] and all(r["math"] for r in two["roots"])
    assert any("Ferrari" in step["say"] for step in roots(1, 2, 3, 4, 5)["steps"])


def product(*all_roots, lead=1):
    c = [F(lead)]
    for root in all_roots:
        c = [a - b * F(root) for a, b in zip(c + [F(0)], [F(0)] + c)]
    return c


def test_roots_that_are_known():
    random.seed(1)
    for _ in range(250):
        known = [F(random.randint(-6, 6), random.choice([1, 1, 2, 3])) for _ in range(random.choice([2, 3, 4]))]
        found = equations.solve(product(*known, lead=random.choice([1, -1, 3, F(1, 2)])))
        assert sorted(x for r in found["roots"] for x in [r["re"]] * r["times"]) == pytest.approx(sorted(map(float, known)))
        assert found["factored"] and found["steps"]


@pytest.mark.parametrize("seed", range(4))
def test_against_numpy(seed):
    """The original used numpy.roots."""
    numpy = pytest.importorskip("numpy")
    random.seed(seed)
    for _ in range(90):
        c = [F(random.choice([-3, -1, 1, 2, 5]))] + [F(random.randint(-40, 40), random.choice([1, 1, 2, 10])) for _ in range(random.choice([2, 3, 4]))]
        mine = [complex(r["re"], r["im"]) for r in equations.solve(c)["roots"] for _ in range(r["times"])]
        assert len(mine) == len(c) - 1
        for his in numpy.roots([float(one) for one in c]):
            near = min(mine, key=lambda one: abs(one - his))
            assert abs(near - his) < 1e-5 * max(1, abs(his)) + (0.02 if len(set(mine)) < len(mine) else 0)
            mine.remove(near)


def test_reading_coefficients():
    assert equations.read(["1/2", "-3.5", "2^3"]) == ([F(1, 2), F(-7, 2), F(8)], False)
    assert equations.read(["1", "√2", "0"])[1] is True
    for texts, which in ((["1", "", "2"], 1), (["1", "2", "x+"], 2), (["10^20", "1", "1"], 0)):
        with pytest.raises(Wrong) as wrong:
            equations.read(texts)
        assert wrong.value.which == which
    loose = equations.solve(*equations.read(["1", "0", "-π"]))
    assert loose["roots"][1]["re"] == pytest.approx(math.sqrt(math.pi)) and "in figures only" in loose["steps"][0]["say"]


# Storage

def test_storage():
    rows = {one["id"]: one["text"] for one in storage.convert("1.5", "giga")["rows"]}
    assert rows == {"bit": "12,000,000,000", "byte": "1,500,000,000", "kilo": "1,500,000", "mega": "1,500", "giga": "1.5", "tera": "0.0015", "peta": "0.0000015", "exa": "0.0000000015"} or rows["exa"] == "1.5"
    assert [one["sign"] for one in storage.convert("1", "byte", 1024)["rows"]] == ["b", "B", "KiB", "MiB", "GiB", "TiB", "PiB", "EiB"]
    assert next(one for one in storage.convert("1", "tera", 1024)["rows"] if one["id"] == "byte")["text"] == "1,099,511,627,776"
    assert storage.convert("256", "mega")["part"] == {"of": "giga", "by": "mega", "all": 1000, "full": 256.0, "over": False}
    assert storage.convert("5", "bit")["part"] == {"of": "byte", "by": "bit", "all": 8, "full": 5.0, "over": False} and storage.convert("5000", "exa")["part"]["over"]
    with pytest.raises(Wrong):
        storage.convert("-1", "byte")


@pytest.mark.parametrize("step", [1000, 1024])
def test_storage_both_ways(step):
    for unit in storage.ORDER:
        for back in storage.convert("12.5", unit, step)["rows"]:
            again = next(one for one in storage.convert(back["plain"], back["id"], step)["rows"] if one["id"] == unit)
            assert float(work_out(again["plain"])) == pytest.approx(12.5)


# The student form

def test_students():
    form = students.Students(Kept())
    assert form.save({})[1] == {"name": "No data entered, fill in the information"}
    assert set(form.save({"name": "123", "phone": "12", "email": "nobody"})[1]) == {"name", "number", "phone", "email"}
    first, wrong = form.save({"name": " Student A ", "number": "007", "phone": "+966 50 123 4567", "email": "a@example.com"})
    assert not wrong and first["name"] == "Student A" and first["key"] == 1
    assert form.save({"name": "Student B", "number": "007"})[1] == {"number": "Student A has this ID already"}
    second, _ = form.save({"name": "Student B", "number": "8"})
    assert form.save({"name": "Student A", "number": "7"}, 1)[0]["key"] == 1 and [one["number"] for one in form.all()] == ["7", "8"]
    at, gone = form.remove(1)
    form.back(at, gone)
    assert [one["key"] for one in form.all()] == [1, 2]


def test_spreadsheet():
    openpyxl = pytest.importorskip("openpyxl")
    form = students.Students(Kept())
    form.save({"name": "=SUM(A1) <&>", "number": "007", "address": "One\nTwo ÄÖ ₿ \x01"})
    sheet = openpyxl.load_workbook(io.BytesIO(form.spreadsheet())).active
    assert [one.value for one in sheet[1]] == ["Name", "Student ID", "Grade", "Section", "Phone", "Email", "Address"]
    assert [one.value for one in sheet[2]] == ["=SUM(A1) <&>", "007", None, None, None, None, "One\nTwo ÄÖ ₿ "] and sheet["A2"].data_type in ("s", "inlineStr")
    assert [sheet.column_dimensions[one].width for one in "ABCDEFG"] == [15, 13, 12, 17, 17, 20, 18] and sheet.freeze_panes == "A2"


# Notes

def test_notes():
    kept = notes.Notes(Kept(), now=lambda: 5)
    one = kept.new()
    assert kept.new() == one
    kept.write(one, "\n  A title  \nand more")
    two = kept.new("Second")
    assert [each["title"] for each in kept.list()] == ["Second", "A title"] and kept.text(one).endswith("more")
    at, gone = kept.remove(one)
    assert kept.text(one) is None
    kept.back(at, gone)
    assert [each["key"] for each in kept.list()] == [two, one]
    kept.write(99, "nobody")
    assert len(kept.list()) == 2


@pytest.mark.parametrize("name", ["utf-8", "utf-8-sig", "utf-16", "cp1252"])
def test_files_of_others(name):
    assert notes.decoded("Grüße, naïve".encode(name)) == "Grüße, naïve"


def test_no_text_file():
    with pytest.raises(ValueError):
        notes.decoded(b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR")


# The timer

def test_timer_by_hand():
    clock = [100.0]
    one = timer.Timer(now=lambda: clock[0], waits=False)
    one.set(60)
    one.start()
    clock[0] += 12.5
    assert one.about() == {"total": 60.0, "left": 47.5, "running": True, "over": False}
    one.pause()
    clock[0] += 1000
    assert one.about()["left"] == 47.5
    one.start(); one.start()
    clock[0] += 50
    assert one.about()["left"] == 0
    one.end()
    assert one.about()["over"] and one.reset() == {"total": 60.0, "left": 60.0, "running": False, "over": False}
    assert one.set(10 ** 9)["total"] == 359_999 and one.set(0)["left"] == 0 and not one.start()["running"]


def test_timer_rings_once_and_on_time():
    rung = []
    one = timer.Timer(ring=lambda: rung.append(time.monotonic()))
    one.set(0.3)
    start = time.monotonic()
    one.start(); time.sleep(0.1); one.pause(); time.sleep(0.2); one.start()
    time.sleep(0.45)
    assert len(rung) == 1 and rung[0] - start == pytest.approx(0.5, abs=0.06) and one.about()["over"]
    one.set(0.1); one.start(); one.reset(); time.sleep(0.2)
    assert len(rung) == 1

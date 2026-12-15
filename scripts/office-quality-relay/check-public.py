import json
import sys
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path
from zipfile import ZipFile


def xml(package, path):
    return ET.fromstring(package.read(path))


def text(element):
    return "".join(node.text or "" for node in element.findall(".//{*}t"))


def runs(value):
    if isinstance(value, str):
        return value
    return "".join(item if isinstance(item, str) else item["text"] for item in value)


def check_word(output, source):
    with ZipFile(output / "expense-policy.docx") as package:
        body = xml(package, "word/document.xml").find("{*}body")
        expected = [source["title"], source["subtitle"]]
        for block in source["blocks"]:
            match block["kind"]:
                case "heading" | "paragraph":
                    expected.append(runs(block["text"]))
                case "list":
                    expected.extend(item if isinstance(item, str) else item["text"] for item in block["items"])
        assert [text(p) for p in body.findall("{*}p") if text(p)] == expected
        styles = [next(iter(node.attrib.values())) for node in body.findall(".//{*}pStyle")]
        assert styles.count("Heading1") == 4 and styles.count("Heading2") == 1
        table = body.findall("{*}tbl")
        assert len(table) == 1
        assert [[text(cell) for cell in row.findall("{*}tc")] for row in table[0].findall("{*}tr")] == [
            source["blocks"][4]["columns"], *source["blocks"][4]["rows"]
        ]
        levels = body.findall(".//{*}numPr/{*}ilvl")
        assert [int(next(iter(node.attrib.values()))) for node in levels] == [0, 0, 1, 1, 0, 0, 0, 0, 0]
        assert "word/numbering.xml" in package.namelist()
        assert source["header"] in text(xml(package, "word/header1.xml"))
        assert source["footer"] in text(xml(package, "word/footer1.xml"))
    print("DOCX: policy text, native headings and table, nine list items across two numbering levels")


def check_cash(output, source):
    inputs = source["inputs"]
    values = {key: Decimal(str(item["value"])) for key, item in inputs.items()}
    forecasts = []
    closing = values["openingCash"]
    for index in range(len(source["months"])):
        sales = values["januarySales"] * (1 + values["monthlyGrowth"]) ** index
        materials = -sales * values["materialsRate"]
        fixed = -values["fixedCosts"]
        net = sales + materials + fixed
        closing += net
        forecasts.append((sales, materials, fixed, net, closing))
    totals = [sum(month[row] for month in forecasts) for row in range(4)]
    with ZipFile(output / "cash-plan.xlsx") as package:
        strings = [text(si) for si in xml(package, "xl/sharedStrings.xml").findall("{*}si")]
        sheet = xml(package, "xl/worksheets/sheet1.xml")
        cells = {c.attrib["r"]: c for c in sheet.findall(".//{*}c")}

        def check_value(ref, expected, formula):
            cell = cells[ref]
            assert cell.get("t") != "e", ref
            assert ((cell.find("{*}f") is not None) == formula), ref
            assert abs(Decimal(cell.findtext("{*}v")) - expected) < Decimal("0.00000001"), ref

        def label(ref):
            return strings[int(cells[ref].findtext("{*}v"))]

        assert label("A1") == source["title"]
        mapped = ("openingCash", "monthlyGrowth", "fixedCosts", "materialsRate")
        for row, key in enumerate(mapped, 3):
            assert label(f"A{row}") == inputs[key]["label"]
            check_value(f"B{row}", values[key], False)
        labels = [source["rows"][key] for key in ("materials", "fixedCosts", "netCashFlow", "closingCash")]
        for row, name in enumerate([inputs["januarySales"]["label"], *labels], 8):
            assert label(f"A{row}") == name
        for col, month, forecast in zip("BCDEFG", source["months"], forecasts, strict=True):
            assert label(f"{col}7") == month
            for row, value in enumerate(forecast, 8):
                check_value(f"{col}{row}", value, (col, row) != ("B", 8))
        for row, value in enumerate(totals, 8):
            check_value(f"H{row}", value, True)
        assert "H12" not in cells
        assert len(sheet.findall(".//{*}f")) == 33
        assert source["sheet"] == xml(package, "xl/workbook.xml").find(".//{*}sheet").get("name")
        chart = xml(package, "xl/charts/chart1.xml")
        assert source["chartTitle"] in text(chart.find(".//{*}title"))
        assert [f.text for f in chart.findall(".//{*}f")] == [
            f"'{source['sheet']}'!$B$7:$G$7", f"'{source['sheet']}'!$B$12:$G$12",
        ]
        points = chart.findall(".//{*}val//{*}pt/{*}v")
        for point, forecast in zip(points, forecasts, strict=True):
            assert abs(Decimal(point.text) - forecast[-1]) < Decimal("0.00000001")
    print(f"XLSX: 33 formula caches match independent Decimal calculation. June cash {closing:.2f}")


def check_deck(output, source):
    cover, kpis, evidence, actions, close = source["slides"]
    chart = evidence["chart"]
    bikes, service = (series["values"] for series in chart["series"])
    revenue = sum(bikes) + sum(service)
    share = sum(service) * Decimal(100) / revenue
    assert [item["value"] for item in kpis["items"]] == [f"${revenue}k", f"{share:.2f}%", "4.8"]
    assert service[0] < service[1] < service[2] and service[2] > bikes[2]
    changes = [(Decimal(series[-1]) / series[0] - 1) * 100 for series in (service, bikes)]
    assert [item["value"] for item in evidence["stats"]] == [f"{change:+.0f}%" for change in changes]
    expected = [
        [cover["title"], cover["subtitle"]],
        [kpis["title"], *(item[key] for item in kpis["items"] for key in ("value", "label"))],
        [evidence["title"], evidence["takeaway"], chart["unit"],
         *(item[key] for item in evidence["stats"] for key in ("value", "caption"))],
        [actions["title"], *(value for card in actions["cards"] for value in [
            card["title"], card["body"], *(field["value"] for field in card["fields"])
        ])],
        [close["title"], close["subtitle"]],
    ]
    with ZipFile(output / "harbor-bikes.pptx") as package:
        assert len(xml(package, "ppt/presentation.xml").find("{*}sldIdLst")) == 5
        for number, required in enumerate(expected, 1):
            slide = xml(package, f"ppt/slides/slide{number}.xml")
            native = [t.text for t in slide.findall(".//{*}t")]
            assert all(value in native for value in required), (number, native)
        assert xml(package, "ppt/slides/slide3.xml").find(".//{*}chart") is not None
        series = xml(package, "ppt/charts/chart1.xml").findall(".//{*}ser")
        assert len(series) == 2
        for actual, expected_series in zip(series, chart["series"], strict=True):
            assert actual.findtext("{*}tx//{*}pt/{*}v") == expected_series["name"]
            assert [pt.text for pt in actual.findall("{*}cat//{*}pt/{*}v")] == chart["categories"]
            assert [int(pt.text) for pt in actual.findall("{*}val//{*}pt/{*}v")] == expected_series["values"]
        assert any(p.startswith("ppt/embeddings/") and p.endswith(".xlsx") for p in package.namelist())
    print(f"PPTX: five editable slides with a native chart and embedded workbook. Service share {share:.2f}%")


if __name__ == "__main__":
    source_path, output_path = map(Path, sys.argv[1:])
    data = json.loads(source_path.read_text())
    check_word(output_path, data["expensePolicy"]["content"])
    check_cash(output_path, data["cashPlan"]["content"])
    check_deck(output_path, data["harborBikes"]["content"])

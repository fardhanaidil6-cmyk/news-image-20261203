# Acceptance checks for the news-image-20261203 entry.
# Written FIRST (test-driven): the build must turn every check green.
# Run: python3 check_poster.py  (from the entry directory)

import os
import struct
import subprocess
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.join(HERE, "entry.png")

MIN_BYTES = 150_000       # winner recipe: artifact >= 150 KB
MAX_BYTES = 1_048_576     # gate: at most 1 MiB
EXPECT_W, EXPECT_H = 1024, 1024
MIN_STORIES = 45
MAX_STORIES = 49

failures = []
warnings = []


def check(name, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    print(f"[{tag}] {name} {detail}")
    if not ok:
        failures.append(name)


def main():
    # --- 1. file exists, PNG magic, size band ---------------------------
    if not os.path.exists(ENTRY):
        check("entry.png exists", False)
        print("FAILED")
        return 1
    data = open(ENTRY, "rb").read()
    check("PNG magic bytes", data[:8] == b"\x89PNG\r\n\x1a\n")
    check("size <= 1 MiB", len(data) <= MAX_BYTES, f"({len(data)} bytes)")
    check("size >= 150 KB (density)", len(data) >= MIN_BYTES,
          f"({len(data)} bytes)")

    # --- 2. IHDR dimensions ---------------------------------------------
    w, h = struct.unpack(">II", data[16:24])
    check("dimensions 1024x1024", (w, h) == (EXPECT_W, EXPECT_H),
          f"({w}x{h})")

    # --- 3. whole PNG: chunk CRCs + IDAT decompresses to full raster ----
    pos = 8
    idat = b""
    ok_chunks = True
    saw_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            ok_chunks = False
            break
        ln = struct.unpack(">I", data[pos:pos + 4])[0]
        tag = data[pos + 4:pos + 8]
        payload = data[pos + 8:pos + 8 + ln]
        crc_stored = struct.unpack(">I", data[pos + 8 + ln:pos + 12 + ln])[0]
        crc_real = zlib.crc32(tag + payload) & 0xFFFFFFFF
        if crc_real != crc_stored:
            ok_chunks = False
        if tag == b"IDAT":
            idat += payload
        if tag == b"IEND":
            saw_iend = True
            break
        pos += 12 + ln
    check("chunk CRCs valid + IEND present", ok_chunks and saw_iend)
    try:
        raw = zlib.decompress(idat)
        expect = EXPECT_H * (1 + EXPECT_W * 3)
        check("IDAT decompresses to full raster", len(raw) == expect,
              f"({len(raw)} vs {expect})")
    except Exception as exc:  # noqa: BLE001
        check("IDAT decompresses to full raster", False, f"({exc})")

    # --- 4. data file: date present, story count in 45..49 --------------
    sys.path.insert(0, HERE)
    import poster_data as d  # noqa: E402

    check("date line is Thursday 3 December 2026",
          "THURSDAY 3 DECEMBER 2026" in d.DATE_LINE, f"({d.DATE_LINE})")
    stories = d.all_stories()
    n = len(stories)
    check("story count 45..49", MIN_STORIES <= n <= MAX_STORIES, f"({n})")
    regions = {s["region"] for s in stories}
    check("regions >= 13", len(regions) >= 13, f"({len(regions)})")
    fields = {s["field"] for s in stories}
    check("fields >= 6", len(fields) >= 6, f"({len(fields)})")
    bad = [s for s in stories
           if not (s.get("kicker") and s.get("headline") and s.get("body"))]
    check("every story has kicker+headline+body", not bad,
          f"({len(bad)} incomplete)")
    dupes = [k for k in {s["headline"] for s in stories}
             if sum(1 for s in stories if s["headline"] == k) > 1]
    check("no duplicate headlines", not dupes, f"({dupes[:3]})")
    # every story must carry its date marker
    nodate = [s["headline"] for s in stories if "3 DEC" not in s.get("date", "")]
    check("every story dated 3 DEC", not nodate, f"({nodate[:3]})")

    # --- 5. main.py fresh run writes byte-identical /output/entry.png ---
    out_dir = "/tmp/news-image-check-out"
    subprocess.run(["rm", "-rf", out_dir], check=False)
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    r = subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                       capture_output=True, text=True, env=env)
    check("main.py exits 0", r.returncode == 0, f"({r.stderr.strip()[:200]})")
    out_path = os.path.join(out_dir, "entry.png")
    if os.path.exists(out_path):
        out_data = open(out_path, "rb").read()
        check("fresh run byte-identical to repo image",
              out_data == data)
        mode = oct(os.stat(out_path).st_mode & 0o777)
        check("output mode 0644", mode == "0o644", f"({mode})")
    else:
        check("fresh run writes /output/entry.png", False)

    # --- 6. briefs fit their column (no overflow) -----------------------
    from build_poster import text_width  # noqa: E402
    col_w = 470  # brief column width in px; scale 1
    too_long = []
    for s in d.BRIEFS:
        line = s["kicker"] + ": " + s["body"]
        if text_width(line, 1) > col_w:
            too_long.append((line, text_width(line, 1)))
    check("all briefs fit one line", not too_long,
          f"({len(too_long)} too long: {[t[0][:40] for t in too_long[:3]]})")

    print()
    if failures:
        print(f"FAILED: {len(failures)} check(s): {failures}")
        return 1
    print("ALL CHECKS GREEN")
    return 0


if __name__ == "__main__":
    sys.exit(main())

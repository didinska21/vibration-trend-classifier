import json, math, os
from pathlib import Path


def med(a):
    a = sorted(a)
    n = len(a)
    return (a[n // 2 - 1] + a[n // 2]) / 2 if n % 2 == 0 else a[n // 2]


def classify(t, v):
    z = [math.log(x) for x in v]
    floor = sorted(z)[int(.75 * (len(z) - 1))] - math.log(5)
    ids = [i for i, x in enumerate(z) if x >= floor]
    if len(ids) < 15 or t[ids[-1]] - t[ids[0]] < 14:
        return "insufficient_data", None

    a, x = [t[i] for i in ids], [z[i] for i in ids]
    y, glitch = x[:], [False] * len(x)
    for i in range(1, len(x) - 1):
        lo, hi = sorted((x[i - 1], x[i + 1]))
        if hi - lo < .38 and (x[i] - hi > .55 or lo - x[i] > .55):
            y[i], glitch[i] = (lo + hi) / 2, True
    base = med(y[:max(6, min(len(y) // 4, 20))])
    n = len(y)
    p = [0.0]
    for q in y:
        p.append(p[-1] + q)
    best = (0.0, -1)
    for k in range(6, n - 6):
        if a[k - 1] - a[0] < 10 or a[-1] - a[k] < 14:
            continue
        d = (p[n] - p[k]) / (n - k) - p[k] / k
        if d > best[0]:
            best = d, k

    onset_i, kind = -1, "no_change"
    if best[0] >= math.log(1.15):
        # A high end relative to the original baseline confirms a persistent shift;
        # an elevated, recovered peak is the alternative confirmed shape.
        end = med(y[max(0, n - max(7, n // 5)):])
        peak = max(y)
        spike = peak - base > math.log(1.35) and peak - end > math.log(1.25) and abs(end - base) < math.log(1.4)
        persistent = end - base >= math.log(1.14)
        if spike or persistent:
            threshold = max(math.log(1.3) if spike else math.log(1.14), min(math.log(1.15), best[0] / 2))
            onset_i = -1
            for i in range(6, n - 1):
                if sum(q > base + threshold for q in y[i:min(n, i + 5)]) >= min(3, n - i):
                    onset_i = i
                    break
            if onset_i < 0:
                onset_i = best[1]
            # Confirm the actual post-onset group also meets the rules' minimums.
            if n - onset_i < 7 or a[-1] - a[onset_i] < 14 or a[onset_i - 1] - a[0] < 10 or onset_i < 6:
                onset_i = -1
            elif spike:
                kind = "spike_recovery"
            else:
                m = max(3, (n - onset_i) // 4)
                if med(y[-m:]) - med(y[-2 * m:-m]) > .12:
                    kind = "sustained_rise"
                else:
                    kind = "step_stable"

    if onset_i >= 0:
        return kind, (a[onset_i - 1] + a[onset_i]) / 2

    # Rule C: only a fresh, supported upward tail of two to five active readings.
    for k in range(max(6, n - 5), n - 1):
        tail = [y[j] for j in range(k, n) if not glitch[j]]
        if not 2 <= len(tail) <= 5 or med(tail) - base < math.log(1.15):
            continue
        if any(q > base + math.log(1.15) for q in tail):
            prior_high = any(y[j] > base + math.log(1.15) and y[j + 1] > base + math.log(1.15) for j in range(6, k - 1))
            mid = (a[k - 1] + a[k]) / 2
            if not prior_high and a[-1] - mid < 7:
                return "insufficient_data", None
    return "no_change", None


def main():
    src, dst = Path(os.getenv("MAKEFUN_INPUT_DIR", "/input")), Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    dst.mkdir(parents=True, exist_ok=True)
    for f in src.glob("*.in"):
        d = json.loads(f.read_text(encoding="utf-8"))
        label, onset = classify(d["timestamps"], d["values"])
        (dst / (f.stem + ".out")).write_text(json.dumps({"label": label, "onset_time": onset}, separators=(",", ":")) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

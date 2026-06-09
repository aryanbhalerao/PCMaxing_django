"""Component compatibility checks.

Ported from the original Express `routes/compatibility.js`. Given a map of
selected parts keyed by category, return a list of human-readable issue strings.
"""


def _detail(part, key):
    """Safely read a spec value from a part's `details` map as a string."""
    if not isinstance(part, dict):
        return ""
    details = part.get("details") or {}
    if not isinstance(details, dict):
        return ""
    value = details.get(key)
    return "" if value is None else str(value)


def _leading_int(value):
    """Parse the leading integer of a string (e.g. '150mm' -> 150). 0 if none."""
    num = ""
    for ch in str(value).strip():
        if ch.isdigit() or (ch == "-" and not num):
            num += ch
        else:
            break
    try:
        return int(num)
    except ValueError:
        return 0


def get_compatibility_issues(parts):
    """`parts` is a dict like {"CPU": {"details": {...}}, "GPU": {...}, ...}."""
    issues = []

    cpu = parts.get("CPU")
    gpu = parts.get("GPU")
    psu = parts.get("PSU")
    case = parts.get("Case")
    mb = parts.get("Motherboard")

    # 1. Motherboard socket vs CPU socket
    if mb and cpu:
        mb_socket = _detail(mb, "Socket")
        cpu_socket = _detail(cpu, "Socket")
        if mb_socket and cpu_socket and mb_socket != cpu_socket:
            issues.append(
                f"Motherboard not compatible with CPU: socket {mb_socket} ≠ {cpu_socket}"
            )

    # 2. GPU card length vs case max GPU length
    if gpu and case:
        gpu_len = _leading_int(_detail(gpu, "Card Length"))
        case_max = _leading_int(_detail(case, "Max GPU Length"))
        if gpu_len > 0 and case_max > 0 and gpu_len > case_max:
            issues.append(
                f"GPU not compatible with Case: card length {gpu_len}mm exceeds case max {case_max}mm"
            )

    # 3. Motherboard form factor vs case motherboard support
    if mb and case:
        mb_ff = _detail(mb, "Form Factor")
        case_mb_support = _detail(case, "Motherboard Support")
        supported = [s.strip() for s in case_mb_support.split("/")]
        if mb_ff and supported and mb_ff not in supported:
            issues.append(
                f"Motherboard not compatible with Case: {mb_ff} not supported "
                f"(supports {case_mb_support})"
            )

    # 4. PSU wattage vs CPU + GPU total TDP
    if psu and (cpu or gpu):
        psu_w = _leading_int(_detail(psu, "Wattage"))
        cpu_tdp = _leading_int(_detail(cpu, "TDP")) if cpu else 0
        gpu_tdp = _leading_int(_detail(gpu, "TDP")) if gpu else 0
        total_w = cpu_tdp + gpu_tdp
        if psu_w > 0 and total_w > 0 and psu_w < total_w:
            issues.append(
                f"PSU not compatible with System: {psu_w}W < CPU ({cpu_tdp}W) + "
                f"GPU ({gpu_tdp}W) = {total_w}W"
            )

    return issues

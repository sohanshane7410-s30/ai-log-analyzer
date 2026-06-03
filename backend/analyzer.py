def analyze_log(content):
    lines = content.splitlines()

    errors = sum(1 for line in lines if "ERROR" in line)
    warnings = sum(1 for line in lines if "WARNING" in line)
    critical = sum(1 for line in lines if "CRITICAL" in line)

    if critical > 0:
        severity = "HIGH"
        summary = "System instability detected"
        root_cause = "Critical failure in system/service"
    elif errors > 1:
        severity = "MEDIUM"
        summary = "Multiple errors detected"
        root_cause = "Possible backend or database issue"
    else:
        severity = "LOW"
        summary = "System is mostly healthy"
        root_cause = "No major issues detected"

    result = {
        "total_logs": len(lines),
        "errors": errors,
        "warnings": warnings,
        "critical": critical,
        "severity": severity,
        "summary": summary,
        "root_cause": root_cause
    }

    return result
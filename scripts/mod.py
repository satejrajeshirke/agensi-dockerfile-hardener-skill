def audit_dockerfile(txt):
    issues = []
    if "USER " not in txt: issues.append("Run as non-root USER")
    if ":latest" in txt: issues.append("Pin base image tag")
    return issues

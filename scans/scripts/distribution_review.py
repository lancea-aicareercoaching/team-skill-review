"""Reassess licensing only for an existing immutable scan; no analyzers or execution."""
import base64
import json
import os
import pathlib
import re
import subprocess
import tempfile
from distribution_policy import derive_decision, validate_report

def main():
    scan = os.environ["SCAN_ID"]
    sha = os.environ["SOURCE_COMMIT"]
    if not re.fullmatch(r"scan-[a-z0-9-]{8,60}", scan) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Invalid review identity")
    folder = pathlib.Path("scans/results") / scan
    result = json.loads((folder / "result.json").read_text())
    report = json.loads((folder / "report.json").read_text())
    evidence = validate_report(result, report, scan, sha)
    repo = evidence["repository"]
    env = {k:v for k,v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
    with tempfile.TemporaryDirectory() as tmp:
        archive = pathlib.Path(tmp) / "source.zip"
        subprocess.run(["curl","--fail","--silent","--show-error","--location","--proto","=https","--proto-redir","=https","--max-time","300","--max-filesize","1000000000","-o",str(archive),f"https://codeload.github.com/{repo}/zip/{sha}"], check=True, env=env)
        decision = derive_decision(evidence, archive)
    payload = (json.dumps(decision, indent=2) + "\n").encode()
    endpoint = f"repos/{os.environ['GITHUB_REPOSITORY']}/contents/scans/results/{scan}/distribution-decision-v2.json"
    prior = subprocess.run(["gh","api",endpoint],capture_output=True,text=True)
    if prior.returncode == 0:
        if base64.b64decode(json.loads(prior.stdout)["content"]) != payload:
            raise ValueError("Existing distribution decision differs; refusing overwrite")
    elif "HTTP 404" in prior.stderr:
        body = {"message":f"Record distribution-only review {scan}","branch":"main","content":base64.b64encode(payload).decode()}
        subprocess.run(["gh","api","--method","PUT",endpoint,"--input","-"],input=json.dumps(body),text=True,check=True)
    else:
        raise ValueError("Cannot read existing distribution decision")
    check = json.loads(subprocess.check_output(["gh","api",endpoint],text=True))
    if base64.b64decode(check["content"]) != payload:
        raise ValueError("Distribution decision readback failed")
    print(json.dumps(decision,indent=2))

if __name__ == "__main__":
    main()

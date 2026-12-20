"""AI infrastructure showcase: synthetic triage, runbook retrieval, local LLM checks."""
import argparse
import collections
import json
import math
import re
import time
import urllib.request
import urllib.error

TRAINING = {
    "identity": ["domain login denied user kerberos authentication", "gpo access denied active directory policy", "account locked password authentication"],
    "network": ["dns resolution timeout network host", "network connection packet loss latency", "dns lookup service unreachable"],
    "storage": ["disk volume full space storage", "smb file share permission volume", "dfs replication backlog file server"],
    "compute": ["cpu saturation process memory high", "server memory pressure process restart", "virtual machine cpu overloaded compute"],
}
RUNBOOKS = {
    "DNS resolution": "Check the configured resolver, query the affected hostname, compare with a known-good client, document errors and escalate if needed.",
    "AD authentication": "Verify account status, domain connectivity and time synchronization. Check authorized event logs before proposing a change.",
    "Storage capacity": "Inspect free space and growth trend. Identify large directories without deleting content. Follow retention and change procedures.",
    "GPO application": "Inspect target OU, security filtering and policy results with gpresult. Compare expected versus effective settings in a test environment.",
    "SMB and DFS": "Check name resolution, share and NTFS access, and replication health. Avoid changing permissions until impact and approval are clear.",
    "Compute pressure": "Inspect CPU, memory, process and VM metrics. Correlate with recent changes and preserve relevant evidence.",
}
def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())

def classify(message):
    """Multinomial naive Bayes trained on synthetic examples; not a production model."""
    groups = {label: collections.Counter(tokens(" ".join(examples))) for label, examples in TRAINING.items()}
    vocabulary = set().union(*(set(c) for c in groups.values()))
    observed = [w for w in tokens(message) if w in vocabulary]
    if not observed:
        return {"category": "unknown", "model_score": None, "review_required": True}
    scores = {}
    for label, counts in groups.items():
        total = sum(counts.values()) + len(vocabulary)
        scores[label] = sum(math.log((counts[w] + 1) / total) for w in observed)
    best = max(scores, key=scores.get)
    denominator = sum(math.exp(s - scores[best]) for s in scores.values())
    return {"category": best, "model_score": round(1 / denominator, 3), "review_required": True}

def retrieve(question, top_k=2):
    query = set(tokens(question))
    ranked = []
    for title, body in RUNBOOKS.items():
        terms = set(tokens(title + " " + body))
        overlap = len(query & terms)
        if overlap:
            ranked.append((overlap, title, body))
    ranked.sort(key=lambda hit: (-hit[0], hit[1]))
    return [{"source": title, "text": body} for _, title, body in ranked[:top_k]]

def local_request(path, payload=None, timeout=5):
    url = "http://127.0.0.1:11434" + path
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.load(response)

def answer(question, model=None):
    hits = retrieve(question)
    result = {"sources": hits, "review_required": True}
    if not hits:
        result["answer"] = "No matching runbook; consult an administrator."
    elif model:
        # Only the local Ollama server receives the question and synthetic context.
        context = "\n".join(f"[{h['source']}] {h['text']}" for h in hits)
        response = local_request("/v1/chat/completions", {
            "model": model, "stream": False, "temperature": 0.1,
            "messages": [
                {"role":"system","content":"Use the supplied runbooks only; cite their titles. If unsure, say so. Recommend read-only diagnostics and human review."},
                {"role":"user","content":f"Runbooks:\n{context}\n\nQuestion:\n{question}"}
            ]}, timeout=120)
        result["answer"] = response["choices"][0]["message"]["content"]
    else:
        result["answer"] = "Retrieved runbooks only; add --model to enable local generation."
    return result

def probe():
    start = time.monotonic()
    try:
        payload = local_request("/v1/models")
        models = [m["id"] for m in payload.get("data", []) if "id" in m]
        return {"reachable": True, "latency_ms": round((time.monotonic()-start)*1000, 1), "models": models}
    except (OSError, ValueError, urllib.error.URLError) as exc:
        return {"reachable": False, "error": str(exc)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    triage = sub.add_parser("triage")
    triage.add_argument("message")
    runbook = sub.add_parser("runbook")
    runbook.add_argument("question")
    runbook.add_argument("--model")
    sub.add_parser("probe")
    args = parser.parse_args()
    if args.command == "triage":
        result = classify(args.message)
    elif args.command == "runbook":
        try:
            result = answer(args.question, args.model)
        except (OSError, ValueError, KeyError, IndexError, urllib.error.URLError) as exc:
            result = {"error": str(exc), "review_required": True}
    else:
        result = probe()
    print(json.dumps(result, indent=2))
    if result.get("reachable") is False or "error" in result:
        raise SystemExit(1)

if __name__ == "__main__":
    main()

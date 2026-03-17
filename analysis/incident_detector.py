import pandas as pd

def analyze_failures(df):
    insights = []

    # Convert status to lowercase for safety
    df["status"] = df["status"].str.lower()

    # 1. Failure Rate
    total = len(df)
    failed = len(df[df["status"] == "fail"])

    failure_rate = (failed / total) * 100 if total > 0 else 0

    if failure_rate > 50:
        insights.append("🚨 High failure rate detected!")

    # 2. Frequent failing tests
    failure_counts = df[df["status"] == "fail"]["test name"].value_counts()

    for test, count in failure_counts.items():
        if count >= 2:
            insights.append(f"⚠️ Test '{test}' is flaky (failed {count} times)")

    # 3. Recent failures (last 3 runs)
    recent = df.tail(3)
    recent_failures = len(recent[recent["status"] == "fail"])

    if recent_failures >= 2:
        insights.append("🔥 Recent failure spike detected!")

    return insights
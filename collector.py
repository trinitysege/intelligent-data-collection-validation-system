import pandas as pd

REQUIRED = ["record_id","name","email","source","collected_at"]

def load_csv(path):
    df = pd.read_csv(path).fillna("")
    missing = set(REQUIRED) - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return df

def validate_records(df):
    frame = df.copy().fillna("")
    for col in REQUIRED:
        if col not in frame:
            frame[col] = ""
    frame["record_id"] = frame["record_id"].astype(str).str.strip()
    frame["email"] = frame["email"].astype(str).str.strip().str.lower()
    frame["name"] = frame["name"].astype(str).str.strip()
    frame["source"] = frame["source"].astype(str).str.strip()
    frame["collected_at"] = frame["collected_at"].astype(str).str.strip()
    duplicate_ids = frame["record_id"].duplicated(keep="first")
    duplicate_emails = frame["email"].duplicated(keep="first") & frame["email"].ne("")
    rows, clean = [], []
    for idx, row in frame.iterrows():
        problems = []
        if not row["record_id"]: problems.append("missing_record_id")
        if not row["name"]: problems.append("missing_name")
        if "@" not in row["email"] or "." not in row["email"].split("@")[-1]: problems.append("invalid_email")
        if not row["source"]: problems.append("missing_source")
        if not row["collected_at"]: problems.append("missing_collection_date")
        if duplicate_ids.iloc[idx]: problems.append("duplicate_record_id")
        if duplicate_emails.iloc[idx]: problems.append("duplicate_email")
        status = "valid" if not problems else "invalid"
        rows.append({**row.to_dict(), "status":status, "issues":";".join(problems)})
        if status == "valid": clean.append(row.to_dict())
    issue_df = pd.DataFrame(rows)
    clean_df = pd.DataFrame(clean, columns=REQUIRED)
    metrics = {"received":len(frame), "valid":len(clean_df), "invalid":len(frame)-len(clean_df),
               "duplicates":int(duplicate_ids.sum()+duplicate_emails.sum())}
    return clean_df, issue_df, metrics

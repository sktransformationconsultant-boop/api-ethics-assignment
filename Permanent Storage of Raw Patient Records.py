# Example: keep only anonymized, relevant fields
clean_records = []
for record in records:
    clean_records.append({
        "age_group": calculate_age_group(record["date_of_birth"]),
        "region": mask_zip(record["zip_code"]),
        "job_category": generalize_job(record["job_title"]),
        "diagnosis_notes": scrub_identifiers(record["diagnosis_notes"])
    })

save_to_database(clean_records)  # store only de-identified data

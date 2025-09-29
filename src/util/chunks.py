def chunk_transcript(entries, chunk_size=2000):
 
    chunks = []
    for i in range(0, len(entries), chunk_size):
        group = entries[i:i+chunk_size]
        if not group:
            continue
        text = " ".join([g["text"] for g in group])
        chunks.append({
            "text": text,
            })
    return chunks

import json, re
from pathlib import Path

def _tokens(text):
    stop={"the","a","an","is","are","of","to","for","and","or","what","when","how","many","does","do","can","may","i","we","company","employee","employees","policy","per","each","this","that","with","be","it","which","according","from","in","on","provide"}
    return [x for x in re.findall(r"[a-z0-9]+",str(text).lower()) if x not in stop]

def load_chunks(path):
    with open(path,encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]

def retrieve(question,chunks,top_k=5,min_score=0.35,year_gte=2025):
    q=set(_tokens(question)); scored=[]
    for item in chunks:
        if year_gte is not None and int(item.get("year",2026)) < int(year_gte): continue
        overlap=len(q & set(_tokens(item["text"])))
        if overlap >= 2: scored.append((overlap/max(1,len(q)),item))
    scored.sort(key=lambda x:x[0],reverse=True)
    return [item for score,item in scored[:top_k] if score>=min_score]

def run_eval(golden_path,chunks_path,output_path):
    with open(golden_path,encoding="utf-8") as handle: golden=[json.loads(line) for line in handle if line.strip()]
    chunks=load_chunks(chunks_path); output=[]
    for n,item in enumerate(golden,1):
        found=retrieve(item["question"],chunks)
        answer=" ".join(x["text"] for x in found[:2]) if found else "I don't have information on that."
        sources=list(dict.fromkeys(x["source"] for x in found))
        output.append({"question_id":f"G{n:02d}","question":item["question"],"answer":answer,"contexts":[x["text"] for x in found],"sources":sources})
    with open(output_path,"w",encoding="utf-8") as handle:
        for row in output: handle.write(json.dumps(row,ensure_ascii=False)+"\n")
    return output

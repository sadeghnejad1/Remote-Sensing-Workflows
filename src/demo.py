"""Compute normalized differences on artificial reflectance, preserving nodata."""
from pathlib import Path
from math import isfinite
import argparse,csv,json
BASE=Path(__file__).resolve().parents[1]

def index(a:float,b:float)->float|None:
    """Return (a-b)/(a+b), or None for a zero denominator."""
    if not all(isfinite(v) and 0<=v<=1 for v in (a,b)): raise ValueError("Reflectance must be finite and within [0,1]")
    return (a-b)/(a+b) if a+b else None

def process(path:Path)->list[dict]:
    """Compute NDVI, NDWI (green/NIR) and NDBI (SWIR/NIR)."""
    result=[]
    with path.open(encoding="utf-8",newline="") as f:
        for r in csv.DictReader(f):
            if r["valid"] not in ("0","1"): raise ValueError("valid must be 0 or 1")
            if r["valid"]=="0":
                result.append({"pixel_id":r["pixel_id"],"ndvi":None,"ndwi":None,"ndbi":None});continue
            red,green,nir,swir=map(float,(r["red"],r["green"],r["nir"],r["swir"]))
            result.append({"pixel_id":r["pixel_id"],"ndvi":index(nir,red),"ndwi":index(green,nir),"ndbi":index(swir,nir)})
    return result

def main()->None:
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--input",type=Path,default=BASE/"data"/"reflectance.csv");p.add_argument("--output",type=Path)
    args=p.parse_args(); data=json.dumps(process(args.input),indent=2,allow_nan=False)
    if args.output: args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(data+"\n",encoding="utf-8")
    else:print(data)
if __name__=="__main__":main()

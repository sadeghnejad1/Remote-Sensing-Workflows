# Remote Sensing Workflows

[![Python checks](https://github.com/sadeghnejad1/Remote-Sensing-Workflows/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/sadeghnejad1/Remote-Sensing-Workflows/actions/workflows/ci.yml) [![Releases](https://img.shields.io/github/v/release/sadeghnejad1/Remote-Sensing-Workflows)](https://github.com/sadeghnejad1/Remote-Sensing-Workflows/releases)

An offline, dependency-free spectral-index workflow using artificial reflectance values.

| Index | Formula |
|---|---|
| NDVI | (NIR - Red) / (NIR + Red) |
| NDWI | (Green - NIR) / (Green + NIR) |
| NDBI | (SWIR - NIR) / (SWIR + NIR) |

`data/reflectance.csv` includes pixel IDs, synthetic unitless band reflectances [0,1], and a valid flag. The valid flag represents a precomputed mask; it is not a real cloud-detection algorithm. Invalid pixels and zero denominators return JSON null.

Run `python -m src.demo --output outputs/indices.json` to store the example output. In real Sentinel or Landsat workflows, band mapping, scaling, QA masking, resampling and alignment must be checked for each product before calculating indices. No satellite downloads, raster reprojection or Earth Engine authentication are required or implemented.

## Example output

![Actual demonstration output from the bundled synthetic sample](docs/demo.svg)


## Quick start

Python 3.12 is the tested runtime. From this repository directory:

```bash
python -m venv .venv
```

Activate with `.venv\Scripts\activate` (Windows CMD) or `source .venv/bin/activate` (macOS/Linux), then:

```bash
python -m pip install -r requirements.txt
python -m src.demo
python -m unittest discover -s tests -v
```

The demonstration works without accounts, credentials or external data services. The workflow under `.github/workflows/ci.yml` repeats the compile, unit-test and CLI checks on GitHub.

## Data and responsible use

See [DATA.md](DATA.md). Bundled data is synthetic and generated for illustration, not field measurements, and contains no private research files. Do not commit credentials or restricted data. There is no claim of operational hazard prediction, validated scientific performance, or reproduction of the author's published findings.

## About

Mostafa Sadeghnejad, Ph.D. | GeoAI and geospatial data science

[MikeGeoAI](https://mikegeoai.com/) · [Research Lab](https://mikegeoai.com/lab.html) · [GitHub profile](https://github.com/sadeghnejad1)

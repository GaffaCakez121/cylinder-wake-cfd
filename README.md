# Vortex shedding behind a cylinder

<!-- navigation -->
[Interactive case study](https://javidgaffar.com/#wake) · [Full portfolio PDF](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf) · [All eight projects](https://github.com/javidgaffar)
<!-- /navigation -->

Opposite signs of vorticity separate on alternating sides of the cylinder. Tracking a patch over several frames shows how the two shear layers feed the wake.

[Portfolio pages 37–39](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf#page=37) · [Standalone study](study.pdf) · [Frame index and checksums](frames.csv)

![Cylinder wake | Vorticity and vortex shedding](assets/w24.png)

## Reading the data

The 32 rendered fields are in assets/w1.png through w32.png. The table maps every frame to its SHA-256 hash. No raw solver dumps or executable files are distributed.

## Scope and limitations

The uniformly scaled frames support a qualitative comparison. A shedding frequency requires verified timestamps and a resolved signal.

## Reproduce the check

Verify all 32 rendered frames against the archived checksums. This checks file integrity only.

Run from the repository root with Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python verify.py
```

## Supporting material

- [wake (mp4)](assets/technical/wake.mp4)

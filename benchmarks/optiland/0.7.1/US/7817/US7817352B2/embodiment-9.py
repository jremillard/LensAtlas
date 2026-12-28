"""US7817352B2/embodiment-9: zoom lens, 8 elements, 6.74 to 19.21 mm, f/1.96 to 3.87. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d16, d20
    1: (6.74, 1.96, 10.2, 2.82, 0.58, 0.487846),
    2: (11.38, 2.68, 4.59, 3.74, 2.92, 0.48777),
    3: (19.21, 3.87, 1.15, 5.23, 6.5, 0.472875),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.98461e-04, -2.03601e-05, 7.01097e-07, -1.03245e-08, 5.90908e-11),
    2: (0.0, 3.8714e-04, -1.30231e-05, -1.46782e-07, 3.28872e-08, -5.5636e-10),
    9: (0.0, -3.14332e-04, 2.43375e-08, -1.12574e-06, 1.85915e-08, 0.0),
    10: (0.0, 3.04348e-04, -5.47777e-06, -5.02203e-07, 1.54264e-08, 0.0),
    15: (0.0, -7.06471e-03, 9.93684e-05, -7.12983e-06, 1.49799e-06, -7.81775e-08),
    16: (0.0, -5.5929e-03, 2.40927e-04, -1.0351e-05, 5.98947e-07, -1.89781e-08),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (36.14, 0.72, (1.80139, 45.45)),  # 1
        (8.483, 1.74, None),
        (56.891, 1.41, (1.9068, 21.2)),
        (-24.955, 1.03, None),
        (-10.738, 0.6, (1.8042, 46.49)),  # 5
        (-200.0, d6, None),
        (8.042, 1.84, (1.497, 81.61)),  # 7: stop
        (-68.006, 0.1, None),
        (7.177, 1.58, (1.497, 81.61)),
        (172.553, 1.58, None),  # 10
        (11.875, 0.6, (1.94595, 17.98)),
        (6.43, 3.22, None),
        (6.958, 1.38, (1.5927, 35.45)),
        (25.063, d14, None),
        (-10.314, 1.2, (1.694, 56.3)),  # 15
        (-100.0, d16, None),
        (INF, 0.64, (1.54892, 69.76)),
        (INF, 0.64, None),
        (INF, 0.64, (1.5168, 64.2)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7817352B2/embodiment-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

"""US10061106B2/example-20: zoom lens, 17 elements, 12.24 to 97.92 mm, f/4.06 to 4.05. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.24, 4.06, 0.6, 34.23, 2.4, 4.48),
    2: (34.63, 4.03, 23.25, 11.77, 9.43, 12.78),
    3: (97.92, 4.05, 53.47, 1.3, 16.0, 12.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.27605e-07, 1.0552e-07, -3.98597e-10, 6.60399e-13),
    7: (0.0, -2.44732e-05, 4.79428e-08, 4.1399e-10, -1.3546e-12),
    14: (0.0, -9.32034e-06, -2.28948e-08, -1.25381e-11, 0.0),
    15: (0.0, 2.52025e-05, -3.19289e-08, 2.30417e-11, 0.0),
    23: (0.0, 8.615e-06, 2.2031e-08, 0.0, 0.0),
    27: (0.0, -5.27238e-06, 4.45361e-08, -5.86662e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (90.0, 2.25, (1.85478, 24.8)),  # 1
        (65.454, 7.76, (1.497, 81.54)),
        (20927.998, 0.15, None),
        (59.213, 5.26, (1.497, 81.54)),
        (171.192, d5, None),  # 5
        (-5028.066, 1.5, (1.88202, 37.22)),
        (15.068, 7.45, None),
        (-20.468, 1.0, (1.618, 63.4)),
        (36.32, 6.0, (2.00069, 25.46)),
        (-35.963, 2.38, None),  # 10
        (-19.044, 1.0, (1.883, 40.76)),
        (-34.702, d12, None),
        (INF, 1.5, None),  # 13: stop
        (21.251, 6.66, (1.58313, 59.38)),
        (11979.842, 1.33, None),  # 15
        (39.852, 3.68, (1.497, 81.54)),
        (-45.826, 0.4, None),
        (60.222, 1.0, (1.91082, 35.25)),
        (14.439, 3.01, (1.497, 81.54)),
        (30.786, 1.2, None),  # 20
        (22.835, 0.8, (1.85478, 24.8)),
        (17.035, 5.25, (1.58313, 59.38)),
        (-46.877, d23, None),
        (204.227, 0.9, (1.83481, 42.73)),
        (10.978, 3.15, (1.80809, 22.76)),  # 25
        (18.341, d26, None),
        (62.161, 8.73, (1.497, 81.54)),
        (-16.373, 1.3, (2.001, 29.13)),
        (-21.214, 12.74, None),
        (INF, 4.0, (1.51633, 64.14)),  # 30
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10061106B2/example-20")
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

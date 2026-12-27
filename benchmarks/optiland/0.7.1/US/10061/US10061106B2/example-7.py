"""US10061106B2/example-7: zoom lens, 17 elements, 12.28 to 98 mm, f/4.07. Optiland 0.7.1.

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
    1: (12.28, 4.07, 0.6, 34.88, 2.51, 6.02),
    2: (34.63, 4.09, 21.63, 11.37, 11.36, 12.62),
    3: (98.0, 4.07, 52.68, 1.3, 19.52, 12.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.77339e-06, 7.59356e-08, -2.74484e-10, 4.67371e-13),
    7: (0.0, -2.40353e-05, -2.17379e-08, 4.85237e-10, -3.05745e-12),
    14: (0.0, -7.74508e-06, -3.08062e-08, -3.85797e-10, 0.0),
    15: (0.0, 1.67327e-05, -3.37654e-08, -4.42299e-10, 0.0),
    23: (0.0, 1.2409e-05, 4.13154e-09, 2.08033e-11, 0.0),
    29: (0.0, 8.38521e-07, -4.73583e-08, 6.37866e-11, -3.10086e-13),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (92.33, 2.3, (1.85478, 24.8)),  # 1
        (66.183, 7.33, (1.497, 81.54)),
        (INF, 0.15, None),
        (58.624, 5.27, (1.497, 81.54)),
        (170.722, d5, None),  # 5
        (199.597, 1.5, (1.88202, 37.22)),
        (13.743, 7.3, None),
        (-21.554, 1.2, (1.59282, 68.62)),
        (30.689, 4.24, (2.00069, 25.46)),
        (-41.517, 1.78, None),  # 10
        (-20.439, 1.3, (1.83481, 42.73)),
        (-45.367, d12, None),
        (INF, 1.5, None),  # 13: stop
        (24.022, 4.0, (1.58313, 59.38)),
        (-5000.0, 4.02, None),  # 15
        (59.547, 3.62, (1.497, 81.54)),
        (-43.776, 0.5, None),
        (46.99, 1.0, (1.91082, 35.25)),
        (15.619, 3.51, (1.497, 81.54)),
        (40.63, 1.2, None),  # 20
        (20.659, 0.8, (1.85478, 24.8)),
        (15.352, 5.79, (1.51633, 64.06)),
        (-48.459, d23, None),
        (142.418, 0.9, (1.83481, 42.73)),
        (10.808, 3.25, (1.80809, 22.76)),  # 25
        (17.5, d26, None),
        (30.0, 1.3, (2.001, 29.13)),
        (19.978, 10.08, (1.51633, 64.14)),
        (-30.675, 10.84, None),
        (INF, 4.0, (1.51633, 64.14)),  # 30
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10061106B2/example-7")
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

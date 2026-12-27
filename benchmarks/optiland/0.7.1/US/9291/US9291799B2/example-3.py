"""US9291799B2/example-3: zoom lens, 9 elements, 3.41 to 9.71 mm, f/2.41 to 4.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d18
    1: (3.41, 2.41, 7.22, 1.84, 1.3),
    2: (5.75, 3.41, 4.09, 1.0, 5.27),
    3: (9.71, 4.61, 0.75, 2.5, 7.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.357, -1.59618e-03, -1.37159e-06, -6.27652e-06, 0.0),
    8: (-2.072, 1.33346e-03, -4.70405e-05, -1.491e-05, -8.27073e-08),
    9: (-2.838, -7.25052e-04, -4.8092e-06, -1.63979e-05, 9.31676e-08),
    13: (0.0, -1.91909e-03, 2.0901e-04, 0.0, 0.0),
    14: (-0.152, 1.25388e-04, 1.66254e-04, 0.0, 0.0),
    16: (0.0, 4.34496e-03, -9.93946e-04, 0.0, 0.0),
    17: (0.0, 5.26957e-03, -1.00616e-03, 0.0, 0.0),
    19: (0.0, -1.31603e-03, 1e-04, 0.0, 0.0),
    20: (0.0, 5e-04, 1e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (200.0, 0.4, (1.72903, 54.04)),  # 1
        (3.324, 1.15, None),
        (INF, 4.7, (1.883, 40.8)),
        (INF, 0.19, None),
        (8.808, 0.8, (1.94595, 17.98)),  # 5
        (12.906, d6, None),
        (INF, -0.5, None),  # 7: stop
        (4.399, 1.43, (1.62263, 58.16)),
        (-36.406, 0.5, None),
        (4.806, 1.08, (1.497, 81.54)),  # 10
        (26.975, 0.4, (2.001, 29.13)),
        (3.363, 0.28, None),
        (5.478, 1.23, (1.53367, 55.82)),
        (-8.143, d14, None),
        (-68.013, 0.95, (1.53367, 55.82)),  # 15
        (-3.53, 0.18, None),
        (-3.143, 0.4, (1.53367, 55.82)),
        (7.849, d18, None),
        (8.435, 1.15, (1.63493, 23.9)),
        (-28.648, 0.3, None),  # 20
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.7, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9291799B2/example-3")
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

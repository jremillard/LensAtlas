"""Zoom lens, 11 elements, 5.3 to 52.97 mm, f/3.53 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d18, d20, d22, d24
    1: (0.7, 19.793, 3.173, 6.448, 1.631, 1.199121),
    2: (13.471, 6.005, 8.817, 3.86, 4.219, 1.197717),
    3: (25.902, 0.78, 15.247, 5.081, 2.999, 1.191864),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 4.5124761e-06, -6.8234929e-05, -1.0835705e-06, -1.9800958e-07),
    18: (0.0, 0.0010962148, -6.7970375e-05, -1.852802e-08, -2.8705809e-07),
    20: (0.0, -4.0020783e-05, 8.120742e-06, -8.4541484e-07, 4.1331968e-08),
    22: (0.0, 0.00027996326, -4.9335459e-06, 2.8869081e-07, -8.9376603e-09),
}  # fmt: skip


def rows(d4, d10, d18, d20, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (26.527, 0.9, 1.84666),  # 1
        (18.111, 0.336, None),
        (18.701, 3.584, 1.72916),
        (164.597, d4, None),
        (22.436, 0.7, 1.883),  # 5
        (5.805, 3.756, None),
        (-21.211, 0.7, 1.72916),
        (17.272, 0.1, None),
        (11.482, 1.629, 1.92286),
        (39.36, d10, None),  # 10
        (INF, 0.8, None),
        (6.381, 1.236, 1.62004),
        (8.986, 0.597, None),
        (9.324, 1.058, 1.76182),
        (4.581, 1.957, 1.62041),  # 15
        (-102.533, 0.1, None),
        (7.77, 1.0, 1.53048),
        (7.928, d18, None),
        (-46468.4, 1.0, 1.607),
        (12.191, d20, None),  # 20
        (8.054, 2.137, 1.53048),
        (97.265, d22, None),
        (INF, 1.5, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7336426B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

"""Zoom lens, 10 elements, 6.57 to 32.07 mm, f/3.5 to 4.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d12, d16, d18
    1: (1.0, 10.59, 1.0, 2.8, 2.5),
    2: (8.04, 3.97, 1.52, 3.62, 4.16),
    3: (13.09, 0.7, 1.0, 7.45, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-13.953, 2.2204e-06, 2.13142e-07, -5.00555e-09, 4.34307e-11),
    4: (-0.282, 5.79412e-05, 1.21102e-05, -3.16947e-07, 3.45495e-09),
    5: (-0.153, -0.00117492, -3.86799e-06, -7.53741e-08, -3.29813e-08),
    9: (0.0, -0.00061553, 9.8936e-06, -2.55834e-06, 1.12022e-07),
    12: (0.0, 0.00336988, 0.000209567, 1.80226e-05, 3.39632e-06),
    17: (-5.509, -0.000486005, 2.05791e-06, 6.81933e-08, -1.63046e-07),
    18: (0.0, -0.000804617, -4.65109e-05, 1.78265e-06, -1.49862e-07),
}  # fmt: skip


def rows(d3, d7, d12, d16, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (17.251, 0.9, 1.84666),  # 1
        (13.327, 3.4, 1.497),
        (-42.643, d3, None),
        (-13.115, 1.0, 1.8061),
        (4.791, 1.28, None),  # 5
        (9.519, 1.8, 1.92286),
        (38.948, d7, None),
        (INF, 0.0, None),
        (3.888, 2.53, 1.52943),
        (39.08, 0.5, 1.72652),  # 10
        (3.988, 1.5, 1.58913),
        (-57.212, d12, None),
        (11.996, 1.3, 1.56383),
        (-35.562, 0.12, None),
        (357.078, 1.0, 1.7432),  # 15
        (6.248, d16, None),
        (14.131, 1.8, 1.4996),
        (137.309, d18, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7450314B2/example-9")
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

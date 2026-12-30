"""Zoom lens, 6 elements, 20.3 to 58.8 mm, f/4.65 to 8.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d13
    1: (6.6945, 5.9273, 12.2306, 4.995797),
    2: (4.523, 5.7507, 5.87, 21.956115),
    3: (2.8691, 3.1263, 2.0, 49.281969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.5111e-06, -1.4483e-07, 5.6684e-10, -1.8918e-11),
    5: (0.0, -0.00015931, -3.298e-07, -6.7818e-08, 1.8924e-09),
    8: (0.0, 0.00011806, 1.0026e-06, 1.9414e-08, 1.4525e-10),
    12: (0.0, 5.1406e-05, -3.2953e-08, 2.6986e-09, 7.4521e-11),
}  # fmt: skip


def rows(d2, d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (148.1707, 1.32, 1.6968),  # 1
        (12.5201, d2, None),
        (12.7367, 4.3, 1.60342),
        (1095.7828, d4, None),
        (-13.769, 1.25, 1.84666),  # 5
        (-37.2492, 1.328, None),
        (27.9939, 3.5, 1.48749),
        (-9.5079, 0.8, None),
        (INF, d9, None),
        (-30.8511, 3.5, 1.60562),  # 10
        (-12.1721, 2.923, None),
        (-9.6883, 1.8, 1.6968),
        (-1000.0, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793532A/example-5")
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

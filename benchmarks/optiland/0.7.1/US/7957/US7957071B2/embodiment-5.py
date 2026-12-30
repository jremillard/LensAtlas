"""Zoom lens, 7 elements, 5 to 19.3 mm, f/2.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17
    1: (17.11, 4.08, 2.49, 0.594812),
    2: (12.05, 5.86, 2.49, 0.585843),
    3: (7.31, 9.91, 1.98, 0.582106),
    4: (4.14, 14.08, 1.94, 0.5822),
    5: (2.05, 20.07, 1.4, 0.590083),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.0012328, 4.9196e-05, -6.1129e-07, 0.0),
    4: (-1.0, -0.0013424, 5.1891e-05, -7.8426e-07, 1.1619e-09),
    7: (-1.0, 1.3758e-06, 1.2745e-05, -9.7795e-07, 0.0),
    8: (-1.0, 0.00013378, 1.608e-05, -1.3847e-06, 0.0),
    12: (-1.0, -3.1294e-05, 4.348e-05, -8.7106e-07, 2.2679e-08),
    13: (-1.0, 0.0002225, 3.2313e-05, -1.5637e-07, 1.1e-08),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (49.757, 0.7, 1.7725),  # 1
        (7.334, 3.31, None),
        (342.56, 0.8, 1.54358),
        (24.928, 0.1, None),
        (19.159, 1.4, 1.92286),  # 5
        (57.522, d6, None),
        (6.314, 2.1, 1.48749),
        (-15.433, 0.1, None),
        (5.92, 1.8, 1.7725),
        (-13.346, 0.9, 1.8061),  # 10
        (3.502, d11, None),
        (30.458, 2.0, 1.54358),
        (-12.239, d13, None),
        (INF, 0.5, 1.51633),
        (INF, 0.51, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7957071B2/embodiment-5")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))

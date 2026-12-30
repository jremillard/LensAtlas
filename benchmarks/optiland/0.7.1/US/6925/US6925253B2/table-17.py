"""Zoom lens for a digital still camera, 5.1-15.3 mm, f/2.75-4.77, table 17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (19.218, 2.763, 1.99, 1.870226),
    2: (8.221, 7.191, 1.99, 1.871522),
    3: (1.873, 14.86, 1.99, 1.873931),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.390916, -0.000333119, -7.91113e-06, 2.10942e-07, -1.05499e-08),
    8: (-0.0946819, -0.000182568, -1.25225e-06, -3.68305e-08, -1.18383e-09),
    13: (0.0, -0.000599418, -2.53415e-05, -1.58225e-07, -1.36821e-07),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (15.549, 1.03, 1.7725),  # 1
        (5.881, 2.178, None),
        (37.79, 1.04, 1.60602),
        (9.029, 2.278, None),
        (13.155, 1.92, 1.74077),  # 5
        (54.94, d6, None),
        (INF, 0.896, None),
        (6.805, 2.17, 1.60602),
        (INF, 0.962, None),
        (11.672, 1.92, 1.6968),  # 10
        (159.321, 0.89, 1.80518),
        (5.773, 0.677, None),
        (15.441, 2.0, 1.60602),
        (-157.952, d14, None),
        (33.561, 1.53, 1.5168),  # 15
        (-33.561, d16, None),
        (INF, 3.37, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6925253B2/table-17")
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

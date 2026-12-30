"""Zoom lens, 10 elements, 5.9 to 23.6 mm, f/3.14 to 3.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d9, d18, d20
    1: (1.0, 15.971, 1.0, 0.997952),
    2: (5.192, 6.028, 4.335, 0.996685),
    3: (14.38, 1.064, 5.948, 0.996945),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (8.90458, 4.51607e-05, -9.20589e-07, 1.90474e-08, -1.27028e-10),
    11: (-0.30716, -0.000320864, -2.2305e-06, 1.31015e-07, -1.42853e-08),
}  # fmt: skip


def rows(d4, d9, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (20.366, 0.8, 1.84666),  # 1
        (14.124, 1.967, None),
        (15.11, 4.9, 1.72916),
        (127.637, d4, None),
        (72.676, 0.8, 1.883),  # 5
        (6.144, 3.409, None),
        (-28.791, 0.8, 1.497),
        (7.631, 2.587, 1.8061),
        (53.039, d9, None),
        (INF, 0.1, None),  # 10
        (10.134, 1.52, 1.6968),
        (-18.621, 1.976, None),
        (12.892, 0.8, 1.883),
        (4.621, 2.422, 1.713),
        (-4.926, 0.8, 1.6398),  # 15
        (5.519, 5.379, None),
        (8.661, 2.373, 1.497),
        (-224.285, d18, None),
        (INF, 1.98, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924938B2/example-1-lens-table-3")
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

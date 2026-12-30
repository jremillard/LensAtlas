"""Zoom lens, 7 elements, 17.8 to 49 mm, f/3.56 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.89  # no value depends on it

POSITIONS = {  # d6, d15
    1: (43.65, 29.76),
    2: (23.0, 38.52),
    3: (3.9, 60.82),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (3.06, 3.22194e-05, -7.98024e-08, 8.51384e-11),
    4: (-0.434, 2.55987e-05, -9.40307e-08, -2.87017e-10),
    15: (-0.326, 6.52226e-05, 2.2066e-07, 2.99119e-10),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (52.69, 1.96, 1.72916),  # 1
        (16.291, 4.21, None),
        (57.893, 2.4, 1.52542),
        (18.535, 5.17, None),
        (23.233, 3.7, 1.68893),  # 5
        (51.199, d6, None),
        (INF, 1.0, None),
        (20.927, 4.0, 1.65844),
        (290.639, 4.74, None),
        (-34.47, 2.22, 1.76182),  # 10
        (102.805, 0.5, None),
        (23.295, 3.88, 1.48749),
        (-30.741, 4.24, None),
        (-32.563, 2.5, 1.52542),
        (-49.27, d15, None),  # 15
        (INF, 0.62, 1.51633),
        (INF, 1.21, None),
        (INF, 0.45, 1.542),
        (INF, 2.8, 1.54424),
        (INF, 0.15, None),  # 20
        (INF, 0.76, 1.5231),
        (INF, 1.06, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7242533B2/example-3")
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

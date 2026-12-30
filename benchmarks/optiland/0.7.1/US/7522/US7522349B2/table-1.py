"""Zoom lens, 10 elements, 4.6 to 23 mm, f/2.6 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.23  # no value depends on it

POSITIONS = {  # d3, d11, d16, d22
    1: (0.5, 13.62, 4.08, 0.593131),
    2: (7.52, 6.6, 9.56, 0.591401),
    3: (11.71, 2.41, 18.59, 0.585175),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.00017612, -9.9892e-07, -1.6228e-10, 0.0),
    6: (0.0, -5.9331e-06, -4.8249e-06, 4.6332e-08, 1.6605e-09),
    12: (0.0, -0.00050736, -4.7667e-06, -9.0896e-07, 0.0),
    13: (0.0, 0.00017827, -3.9261e-06, -9.3137e-07, 0.0),
}  # fmt: skip


def rows(d3, d11, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (22.469, 1.0, 1.84666),  # 1
        (16.214, 3.82, 1.72916),
        (140.015, d3, None),
        (125.764, 0.8, 1.883),
        (5.743, 3.68, None),  # 5
        (-21.767, 1.0, 1.8061),
        (62.149, 0.1, None),
        (14.885, 2.5, 1.84666),
        (-23.505, 0.5, None),
        (-18.76, 1.0, 1.7725),  # 10
        (527.32, d11, None),
        (7.137, 2.7, 1.58636),
        (-13.285, 0.1, None),
        (5.747, 1.64, 1.48749),
        (13.408, 0.8, 1.84666),  # 15
        (4.033, d16, None),
        (15.332, 2.54, 1.58913),
        (-26.683, 2.3, None),
        (INF, 1.2, 1.51633),
        (INF, 0.61, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7522349B2/table-1")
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

"""Zoom lens, 8 elements, 5.97 to 20.1 mm, f/2.88 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (24.09, 4.4, 5.85, 0.523442),
    2: (7.62, 4.27, 13.99, 0.536728),
    3: (2.56, 4.12, 22.39, 0.545867),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.04742, 2.9047e-05, -9.00594e-07, -3.40817e-09, -3.22499e-11),
    10: (-1.03518, -0.000115123, -3.9001e-06, -9.83696e-08, -6.11202e-10),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (23.157, 1.7, 1.853),  # 1
        (10.478, 2.31, None),
        (62.965, 1.0, 1.882997),
        (8.497, 2.64, None),
        (13.3, 2.5, 1.84666),  # 5
        (52.65, d6, None),
        (INF, 0.8, None),
        (8.233, 2.6, 1.51633),
        (-49.857, 0.43, None),
        (10.259, 3.37, 1.73077),  # 10
        (-11.006, 0.7, 1.72825),
        (5.517, d12, None),
        (33.423, 1.3, 1.48749),
        (-33.423, d14, None),
        (23.5, 1.8, 1.48749),  # 15
        (-45.645, 1.2, None),
        (INF, 1.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6970298B1/example-1")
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

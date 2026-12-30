"""Zoom lens, 8 elements, 5.5 to 16.5 mm, f/2.55 to 4.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (14.24, 5.02, 1.0, 1.487221),
    2: (4.39, 4.59, 9.56, 1.482915),
    3: (1.01, 1.34, 18.23, 1.49118),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000165845, -3.59273e-07, 1.45015e-08, -1.03399e-10),
    10: (0.0, -0.000451789, -1.37143e-05, 1.65165e-06, -1.7958e-07),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (26.124, 0.8, 1.7433),  # 1
        (8.081, 1.7, None),
        (41.202, 0.8, 1.804),
        (7.977, 2.0, None),
        (11.377, 2.0, 1.846659),  # 5
        (34.56, d6, None),
        (8.026, 2.08, 1.772499),
        (36.765, 1.21, None),
        (INF, 0.5, None),
        (10.357, 1.83, 1.7433),  # 10
        (-7.057, 0.7, 1.698947),
        (5.746, d12, None),
        (17.773, 1.52, 1.696797),
        (305.433, d14, None),
        (10.446, 2.3, 1.563839),  # 15
        (49.455, 2.0, None),
        (INF, 2.61, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888683B2/example-1")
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

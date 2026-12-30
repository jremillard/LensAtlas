"""Zoom lens, 10 elements, 8.12 to 45.87 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.41  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18, d22
    1: (1.471, 26.364, 6.312, 4.165, 1.03135),
    2: (13.534, 12.153, 6.874, 6.75, 1.05352),
    3: (21.129, 2.0, 18.019, 5.994, 1.03952),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.4108e-05, -6.6234e-08, 1.4549e-09, 3.9325e-11),
    15: (0.0, -0.00038, -1.6e-05, -1.4136e-08, -2e-08),
    16: (0.0, 1.6e-05, -9.0547e-06, -5.6e-08, -1.4e-08),
    18: (0.0, 2.7046e-05, -1.1969e-07, -1.5428e-08, 2.5171e-10),
}  # fmt: skip


def rows(d3, d9, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (26.761, 1.2, 1.84666),  # 1
        (18.658, 4.64, 1.67003),
        (143.007, d3, None),
        (37.646, 1.0, 1.72916),
        (8.182, 4.74, None),  # 5
        (-30.123, 0.8, 1.72916),
        (34.951, 0.2, None),
        (16.838, 1.92, 1.84666),
        (65.177, d9, None),
        (12.083, 2.56, 1.58913),  # 10
        (-83.412, 0.39, None),
        (6.976, 2.36, 1.62299),
        (-478.343, 0.62, 1.71736),
        (5.948, 1.23, None),
        (8.539, 1.0, 1.525),  # 15
        (8.92, d16, None),
        (15.527, 1.76, 1.63908),
        (65.783, d18, None),
        (INF, 1.35, 1.5488),
        (INF, 0.6, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7286298B2/table-7")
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

"""Zoom lens, 8 elements, 6.66 to 18.85 mm, f/4.47 to 5.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d6, d11, d17, d19
    1: (0.35, 14.74, 12.68, -0.001197),
    2: (10.07, 3.1, 14.6, 0.000181),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    5: (1.8205941, -0.00014202532, 7.1781566e-05, -8.6863684e-05, 1.4145887e-05, 9.1188743e-07, 4.6872439e-08, -2.5387916e-08, -1.0398101e-08, -1.1495803e-09, 5.8358231e-10),
    6: (-2.4760056, 7.3141867e-05, -0.00014716244, 2.9762562e-05, 1.9800893e-06, 4.0357352e-07, 5.8136643e-08, -2.4487058e-08, -5.9287218e-09, -4.8049945e-10, 4.4091685e-10),
    16: (2.2382971, -0.0022404145, 0.0017562041, -0.0056192401, 0.0021588192, 8.6049096e-06, -0.00026483992, -7.9361455e-05, -4.8978953e-06, 6.6130382e-05, -2.2273502e-05),
    17: (4.1685197, -0.00099917874, 0.0025854806, 0.00044154191, -0.0004078694, -6.0627627e-05, 6.744982e-05, 5.2708384e-05, 5.3740206e-06, -2.4370307e-05, 5.8671554e-06),
}  # fmt: skip


def rows(d6, d11, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (30.7982, 0.75, 1.80518),  # 1
        (11.0001, 2.9, None),
        (INF, 8.9, 1.7859),
        (INF, 0.05, None),
        (15.0026, 2.46, 1.58809),  # 5
        (-19.2166, d6, None),
        (-24.3926, 0.58, 1.834),
        (8.4442, 1.0, None),
        (-23.7783, 0.56, 1.54814),
        (8.3462, 1.84, 1.84666),  # 10
        (-58.4469, d11, None),
        (INF, 0.5, None),
        (6.3023, 3.71, 1.84666),
        (-10.2514, 0.8, 1.92286),
        (4.8588, 0.1, None),  # 15
        (4.3969, 2.3, 1.51007),
        (-50.7759, d17, None),
        (INF, 0.85, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7180684B1/table-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))

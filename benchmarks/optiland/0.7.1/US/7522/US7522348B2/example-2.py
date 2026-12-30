"""Zoom projection lens, 11 elements, 0.996 to 1.196 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d12, d19, d23
    1: (1.053, 0.865, 0.037, 0.235, -0.008480993),
    2: (0.922, 0.81, 0.193, 0.265, -0.0106485),
    3: (0.802, 0.748, 0.367, 0.273, -0.01291768),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-3.7088768, 1.4443614, -5.1486611, 4.8952889, -1.3587737, 8.6326766, -19.324393, 9.5706145, 6.1221299, -2.1023394, -6.6090427, 3.8918095),
    4: (-2.0633418, 1.4583878, -7.1311892, 13.153565, -11.532876, 2.7807564, 3.4181175, -0.05573676, -4.3143887, -1.1820246, 4.1130515, -0.42767591),
}  # fmt: skip


def rows(d4, d8, d12, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (4.71, 0.095, 1.56384),  # 1
        (1.039, 0.115, None),
        (0.547, 0.121, 1.53159),
        (0.388, d4, None),
        (5.45, 0.217, 1.834),  # 5
        (-2.867, 0.011, None),
        (1.627, 0.134, 1.7725),
        (2.232, d8, None),
        (3.87, 0.053, 1.69895),
        (1.213, 0.041, None),  # 10
        (1.121, 0.235, 1.48749),
        (-1.915, d12, None),
        (1.372, 0.053, 1.62041),
        (0.882, 0.235, None),
        (-0.746, 0.058, 1.834),  # 15
        (2.716, 0.362, 1.497),
        (-0.82, 0.011, None),
        (8.15, 0.232, 1.56384),
        (-2.018, d19, None),
        (2.969, 0.304, 1.62041),  # 20
        (-2.652, 0.468, None),
        (INF, 1.419, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7522348B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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

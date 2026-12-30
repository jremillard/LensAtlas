"""Wide-angle lens, 6 elements, 2.68 mm, f/2.4025. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-8.177, 0.184, -0.097, 0.035, 0.017, -0.034, 0.023, -0.008, 0.001, 0.0),
    2: (-99.0, 0.247, 0.009, -0.272, 0.565, -0.314, -0.456, 0.894, -0.573, 0.129),
    3: (-18.227, -0.023, -0.093, 2.718, -28.731, 154.1, -483.0, 887.5, -885.9, 369.7),
    4: (-1.885, 0.001, -0.095, -0.467, 1.886, -2.784, 0.887, 1.888, -2.038, 0.598),
    5: (2.507, -0.178, 0.308, -1.01, 2.298, -3.163, 2.464, -0.982, 0.135, 0.011),
    6: (-0.856, -0.249, 0.485, -1.091, 1.904, -2.247, 1.696, -0.781, 0.199, -0.022),
    7: (92.137, -0.005, 0.046, -0.052, 0.021, 0.008, -0.011, 0.005, -0.001, 0.0),
    8: (-0.964, 0.032, 0.152, -0.318, 0.331, -0.212, 0.086, -0.021, 0.003, 0.0),
    9: (35.597, 0.011, 0.125, -0.286, 0.262, -0.143, 0.048, -0.01, 0.001, 0.0),
    10: (7.251, 0.161, -0.125, -0.015, 0.057, -0.033, 0.01, -0.002, 0.0, 0.0),
    11: (-8.664, 0.078, -0.241, 0.163, -0.049, 0.006, 0.0, 0.0, 0.0, 0.0),
    12: (-1.015, -0.197, 0.064, -0.008, -0.002, 0.001, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.3138, 0.3807, 1.5459),  # 1
    (21.9015, 0.9067, None),
    (5.4013, 0.9575, 1.5459),
    (-1.5768, 0.02, None),
    (3.4999, 0.23, 1.6795),  # 5
    (1.9398, 0.6, None),
    (-17.9929, 1.0011, 1.5459),
    (-1.4813, 0.02, None),
    (23.3757, 0.3995, 1.6461),
    (-6.8086, 0.3214, None),  # 10
    (-4.6119, 0.36, 1.6461),
    (1.5783, 0.2332, None),
    (INF, 0.11, 1.5183),
    (INF, 0.625, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12061316B2/table-9")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

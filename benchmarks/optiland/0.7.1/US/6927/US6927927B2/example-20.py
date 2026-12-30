"""Miniature camera lens, 3 elements, 2.357 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.08239, -0.00051231, -0.031114, 0.020505),
    2: (0.0, -0.22908, 0.19307, -0.66911, 1.1352),
    4: (0.0, -0.31044, -0.13877, 0.59855, -3.4008),
    5: (0.0, 0.19846, 0.34588, -1.0718, 2.2259),
    6: (-0.85706, 1.6786, 0.77941, -2.1235, 2.9745),
    7: (-0.77975, 0.51811, 0.40947, -0.41631, 0.19224),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.284, 0.988, 1.53048),  # 1
    (8.603, 0.249, None),
    (INF, 0.231, None),
    (2.351, 1.0, 1.53048),
    (-0.806, 0.367, None),  # 5
    (-0.328, 0.7, 1.5834),
    (-0.557, 0.2, None),
    (INF, 0.5, 1.5168),
    (INF, 0.3326273, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-20")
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

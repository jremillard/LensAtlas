"""Projection lens, 8 elements, 5.19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (10.07125, 1.42203e-05, -1.1215e-08, 8.27069e-12, -3.05092e-15),
    2: (-3.37495, 1.25851e-05, 9.03585e-09, -3.32153e-11, 1.65379e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (205.0, 4.0, 1.52),  # 1
    (41.5317, 9.8028, None),
    (58.3836, 3.5, 1.62),
    (18.2744, 10.4571, None),
    (357.475, 2.4, 1.49),  # 5
    (18.9214, 61.3242, None),
    (38.2723, 5.1, 1.81),
    (-525.5819, 23.7571, None),
    (24.5743, 4.0, 1.49),
    (-39.3351, 0.9763, None),  # 10
    (-22.2536, 2.0, 1.85),
    (15.2251, 6.5, 1.5),
    (-25.7044, 3.8957, None),
    (30.9257, 6.0, 1.67),
    (-30.8029, 3.0437, None),  # 15
    (INF, 10.0, 1.52),
    (INF, 4.5, None),
    (INF, 3.0, 1.49),
    (INF, 0.48, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7505209B2/table-3")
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

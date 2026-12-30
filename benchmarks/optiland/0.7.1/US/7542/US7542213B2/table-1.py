"""Zoom projection lens, 10 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    3: (0.0, 0.056616, 0.32669, -0.67798, 0.83947, 0.43344, -1.4825, -1.4743, 2.2586, 0.0, 0.0),
    4: (0.0, 0.14255, -0.33629, 0.84327, -0.65992, -0.44818, -0.0012257, -0.59949, 0.97137, 0.0, 0.0),
    12: (0.0, 0.0, 1.6971, 0.0, -10.461, 0.0, 47.201, 0.0, -124.47, 0.0, 142.57),
    13: (0.0, 0.0, 1.8856, 0.0, -10.669, 0.0, 50.897, 0.0, -150.69, 0.0, 202.34),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.999, 0.0624, 1.62041),  # 1
    (0.9043, 0.2863, None),
    (19.6555, 0.114, 1.51007),
    (2.8618, 0.5925, None),
    (44.2508, 0.102, 1.834),  # 5
    (-5.3355, 0.0163, None),
    (2.2209, 0.1617, 1.834),
    (-13.5546, 0.1085, None),
    (INF, 0.8172, None),
    (1.5654, 0.1709, 1.48749),  # 10
    (-3.4049, 0.0163, None),
    (INF, 0.0651, 1.68458),
    (1.8261, 0.2465, None),
    (-0.7168, 0.0461, 1.84666),
    (2.853, 0.3875, 1.497),  # 15
    (-0.9324, 0.0109, None),
    (56.303, 0.3142, 1.801),
    (-1.4913, 0.0163, None),
    (4.0896, 0.197, 1.79952),
    (-7.4908, 0.5372, None),  # 20
    (INF, 1.4109, 1.51633),
    (INF, -0.000105, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7542213B2/table-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

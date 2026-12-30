"""Small camera lens, 4 elements, 4.34 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.030461, -0.057968, -0.0050086, 0.0),
    2: (1.2822, -0.03253, 0.00065877, 0.0),
    4: (-11.766, 0.025497, -0.011011, 0.0),
    5: (0.0, -0.013653, -0.024989, 0.0025114),
    6: (-0.8742, 0.24172, -0.031173, 0.011131),
    7: (-0.6172, 0.086272, 0.02573, 0.00012117),
    8: (-8.9329, 0.0013227, -7.7576e-05, 0.0),
    9: (-0.0, -0.00048201, -0.00036677, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-30.0, 0.6, 1.5831),  # 1
    (-3.39, 0.05, None),
    (INF, 0.05, None),
    (6.47, 0.63, 1.5256),
    (-118.66, 1.17, None),  # 5
    (-0.67, 0.5, 1.5839),
    (-1.15, 0.05, None),
    (2.34, 2.0, 1.5256),
    (146.49, 1.87, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7009784B2/embodiment-4")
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

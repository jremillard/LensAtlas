"""Small very wide-angle lens, 4 elements, 0.82 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.041  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.007105, 0.0001962, 1.277e-06, -1.423e-07),
    4: (-1.1252, 0.02963, -0.004267, -0.000411, 0.0),
    5: (-0.175, 0.03929, -0.008948, -3.234e-05, 0.0),
    8: (-1.8886, 0.03033, 0.003322, -0.01605, 0.009577),
    9: (-3.4541, -0.1654, 0.1743, -0.02653, 0.002574),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.31, 0.7, 1.5251),  # 1
    (4.048, 2.055, None),
    (-8.022, 0.7, 1.5251),
    (1.274, 0.595, None),
    (2.075, 4.457, 1.6073),  # 5
    (2.898, 0.202, None),
    (INF, 0.4, None),
    (1.402, 2.424, 1.5251),
    (-0.875, 0.809, None),
    (INF, 0.3, 1.5891),  # 10
    (INF, 0.275, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-20")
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

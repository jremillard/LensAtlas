"""Small wide-angle lens, 4 elements, 1.04 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.9375, -0.00364, -0.0008344, -0.0013, 8.247e-05),
    5: (-0.0297, 0.01222, -0.001196, -0.0007928, -4.011e-05),
    7: (-2.3978, 0.07676, 0.06389, -0.4182, 0.6756),
    8: (-1.3704, 0.05763, 0.01552, 0.01726, 0.02943),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.883, 0.7, 1.5425),  # 1
    (5.449, 0.985, None),
    (-9.936, 0.7, 1.5251),
    (1.302, 0.44, None),
    (2.387, 4.5, 1.6073),  # 5
    (2.234, 0.1, None),
    (1.096, 2.44, 1.5425),
    (-1.318, 1.287, None),
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-1")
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

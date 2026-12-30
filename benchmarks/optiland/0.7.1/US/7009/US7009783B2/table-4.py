"""Comparison example, pickup lens for a small camera, 4 elements, 3.799 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.2277, 0.01506, -0.001981, -0.0009393, 0.0002354),
    2: (0.0, -0.0004867, -0.003141, 0.000542, -2.214e-07),
    5: (0.0, -0.01278, 0.0009956, -0.004357, 0.002534),
    6: (0.0, -0.009681, -0.003167, -0.004366, 0.002074),
    7: (0.0, 0.0274, 0.0196, -0.0108, 0.006145),
    10: (-0.2896, 0.02136, 0.012, -0.002574, 0.0009287),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.55, 0.9, 1.53),  # 1
    (-3.3, 1.25, None),
    (INF, 0.05, None),
    (INF, 0.07, None),
    (1.821, 0.85, 1.53),  # 5
    (-5.661, 0.3, None),
    (-1.58, 0.7, 1.583),
    (2.647, 0.04, None),
    (2.647, 1.7, 1.53),
    (-2.051, 1.3958, None),  # 10
    (INF, 1.0, 1.523),
    (INF, 0.8361089, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7009783B2/table-4")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))

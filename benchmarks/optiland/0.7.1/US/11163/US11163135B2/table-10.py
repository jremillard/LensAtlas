"""Miniature camera lens, 6 elements, 5.996 mm, f/1.816. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00333, 0.000863, -0.000912, 0.00038, -8.36e-05),
    2: (0.0, 1.9e-05, -0.000112, -0.000264, -9.37e-05, 5e-05),
    3: (0.0, 0.00384, -0.00119, -0.00105, 3.54e-06, -8.37e-05),
    6: (0.0, 0.0386, 0.0414, -0.0296, 0.0349, 0.00125),
    7: (0.0, -0.00129, -0.00112, 0.0435, -0.0371, -2.06e-11),
    8: (0.0, 0.00997, 0.0227, 0.0173, -0.0159, -2.76e-11),
    9: (0.0, -0.0687, 0.00922, 0.00168, 0.000381, -0.000161),
    10: (0.0, -0.00675, 0.0032, -0.00445, 0.000444, 1.73e-05),
    11: (0.0, 0.0949, -0.0224, 0.00144, 0.000224, -2.47e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.943, 0.796, 1.5441),  # 1
    (3.242, 0.01, None),
    (1.864, 0.743, 1.5441),
    (6.818, 0.01, None),
    (3.896, 0.23, 1.65038),  # 5
    (1.559, 0.9, None),
    (-3.463, 0.23, 1.65038),
    (-2.859, 0.925, None),
    (-5.078, 0.25, 1.5441),
    (-14.45, 0.196, None),  # 10
    (-2.801, 0.559, 1.65038),
    (-4.549, 0.01, None),
    (INF, 0.11, 1.5168),
    (INF, 0.555, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11163135B2/table-10")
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

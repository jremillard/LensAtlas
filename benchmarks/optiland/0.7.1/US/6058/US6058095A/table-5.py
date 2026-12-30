"""Disc objective of two lenses, NA 0.80, 1.83 mm, table 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 1
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.133331, -0.00396302, -0.00136579, -0.000269158, -1.40877e-05, 1.30101e-06, -1.48648e-05),
    2: (-3.211588, 0.00307942, -0.00169672, -0.00152057, -0.000710548, -0.000165963, 0.000261243),
    3: (-0.090747, -0.00093393, -0.00405559, -0.00606131, -0.00497401, -0.00318784, -0.00784888),
    4: (-1932.30073, 0.180398, -0.249506, -0.392373, 2.45165, 2.03472e-13, 1.24909e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.15182, 2.085603, 1.494122),  # 1
    (8.28264, 0.311261, None),
    (1.08326, 1.436933, 1.587007),
    (-4.03999, 0.2, None),
    (INF, 0.1, 1.533),  # 5
    (INF, 0.0, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6058095A/table-5")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f1"] = focal_length(build(ROWS[0:2], first=1))
out["image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))

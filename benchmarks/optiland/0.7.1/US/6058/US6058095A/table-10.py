"""Disc objective of two lenses, NA 0.89, 2.5 mm, table 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.68  # um
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.217514, -0.000931418, -0.00025465, 6.74176e-06, -4.26555e-06),
    2: (-268.285588, 0.00370816, -0.000238371, -0.000249985, 5.17264e-05),
    3: (-0.424397, 0.0141105, 0.00538826, 0.00239631, -0.000448922),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.78048, 2.499596, 1.493009),  # 1
    (-26.7092, 0.368815, None),
    (1.51391, 2.137504, 1.493009),
    (-9.0, 0.1, None),
    (INF, 0.1, 1.5769),  # 5
    (INF, 0.0, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6058095A/table-10")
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

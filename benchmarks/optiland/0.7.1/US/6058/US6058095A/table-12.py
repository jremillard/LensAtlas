"""Disc objective of two lenses, NA 0.71, 0.704 mm, table 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 1
EPD = 0.035  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.230993, -0.067862, 0.140833, 0.0348581, -1.49134, -3.27087, 0.0954103),
    2: (-7.470389, 0.164931, 0.166114, 0.579542, -7.4767, -41.7068, 170.241),
    3: (-0.133476, -0.122398, -0.254028, -3.63976, -25.3712, 8.28936, -515.431),
    4: (-1188.332634, 0.454966, 0.304699, -63.2742, 477.11, -584.725, -2956.38),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.9594, 0.292788, 1.494122),  # 1
    (2.80442, 0.0, None),
    (0.46942, 0.407387, 1.587007),
    (5.03874, 0.3, None),
    (INF, 0.1, 1.533),  # 5
    (INF, 0.0, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6058095A/table-12")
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

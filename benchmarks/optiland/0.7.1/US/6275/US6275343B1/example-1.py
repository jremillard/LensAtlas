"""Telecentric projector lens with prism, 14 mm F/3, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.7  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -8.6804e-06, -3.2983e-08, 1.2539e-11),
    5: (0.0, -9.0326e-06, 4.2587e-08, -7.534e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (179.586, 3.5, 1.48749),  # 1
    (22.101, 8.0, None),
    (31.041, 4.5, 1.4914),
    (17.683, 41.7, None),
    (25.501, 2.5, 1.80518),  # 5
    (75.273, 0.5, None),
    (INF, 15.0, None),
    (-114.056, 2.2, 1.7552),
    (19.23, 8.0, 1.618),
    (-34.146, 0.3, None),  # 10
    (76.958, 2.0, 1.65412),
    (26.263, 4.3, None),
    (189.654, 5.7, 1.497),
    (-42.453, 0.3, None),
    (28.027, 9.0, 1.497),  # 15
    (-119.185, 5.0, None),
    (INF, 27.0, 1.5168),
    (INF, 1.395187, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6275343B1/example-1")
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
out["f_12"] = focal_length(build(ROWS[0:6], first=1))
print(json.dumps(out))

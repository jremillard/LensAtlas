"""Projection lens, 8 elements, 100 mm, f/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.221211, -4.60253e-07, 1.80221e-11, -1.37957e-15, -2.24295e-19),
    3: (-0.00327266, 5.13439e-07, -8.80387e-11, 1.92314e-14, -2.83344e-18),
    11: (-0.0126443, 1.072e-06, -4.88974e-11, 3.45675e-13, -1.90975e-16),
    12: (-0.039329, 7.64942e-07, -3.31122e-10, 7.64502e-13, -2.46459e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-14285.7, 3.57, 1.49217),  # 1
    (-571.43, 39.32, None),
    (217.59, 7.14, 1.49217),
    (375.94, 9.77, None),
    (208.85, 22.64, 1.59143),  # 5
    (-85.036, 2.5, 1.72311),
    (1785.7, 5.21, None),
    (67.116, 20.29, 1.59143),
    (-1098.9, 17.78, None),
    (240.81, 2.64, 1.49217),  # 10
    (502.77, 37.7, None),
    (-36.573, 3.0, 1.49217),
    (INF, 4.64, None),
    (INF, 12.14, 1.54),
    (INF, -0.1493833, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4976525A/embodiment-4")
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
print(json.dumps(out))

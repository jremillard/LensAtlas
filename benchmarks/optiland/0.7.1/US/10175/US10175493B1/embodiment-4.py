"""Infrared dot projector lens f/2.22, 3.24 mm, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.16  # no value depends on it
DISTANCE = 720.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.066711, 0.0054775, 0.00070765, -0.032892, -0.029521),
    9: (-0.17888, 0.19525, 0.36445, -0.01747, 0.0),
    10: (1.2865, -0.13965, 5.3128, -13.691, 0.0),
    11: (-0.70351, 0.9558, 2.9201, 3.3662, -20.5),
    12: (-4.8663, 0.61009, 1.7571, -3.6877, 1.8328),
    13: (-0.25812, 0.15708, -0.067566, -0.0071546, 0.89221),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.018, None),  # 1
    (INF, 0.312, 1.451),
    (INF, 0.018, None),
    (INF, 0.396, 1.508),
    (INF, 0.096, None),  # 5
    (1.38, 0.607, 1.669),
    (3.314, 0.06, None),
    (0.931, 0.524, 1.618),
    (0.688, 0.688, None),
    (-0.848, 0.36, 1.618),  # 10
    (-0.726, 0.161, None),
    (-0.899, 0.6, 1.618),
    (-0.917, 0.241, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10175493B1/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))

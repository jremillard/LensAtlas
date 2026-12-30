"""Relay module for a rigid endoscope, each half of five parts cemented together, 1:1, F/3.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 1.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (18.49, -3.019e-06, -3.764e-09, -6.49e-12),
    6: (18.49, 3.019e-06, 3.764e-09, 6.49e-12),
    8: (18.49, -3.019e-06, -3.764e-09, -6.49e-12),
    13: (18.49, 3.019e-06, 3.764e-09, 6.49e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-110.974, 13.985, 1.807),  # 1
    (-21.284, 3.006, 1.578),
    (37.398, 164.099, 1.792),
    (-37.398, 3.0, 1.578),
    (21.284, 13.985, 1.807),  # 5
    (110.974, 1.0, None),
    (INF, 1.0, None),
    (-110.974, 13.985, 1.807),
    (-21.284, 3.006, 1.578),
    (37.398, 164.099, 1.792),  # 10
    (-37.398, 3.0, 1.578),
    (21.284, 13.985, 1.807),
    (110.974, 1.017, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993817A/appendix-1b")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))

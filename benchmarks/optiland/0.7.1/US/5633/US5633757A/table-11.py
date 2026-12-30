"""Projection lens for a television tube, 84.945 mm, six lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.806323, -3.777e-08, -3.712e-10, 5.264e-14, 6.079e-18),
    2: (3.278113, -7.632e-10, -4.493e-10, 1.08e-13, -9.151e-18),
    4: (-2.063868, -4.495e-08, -6.479e-11, -5.953e-14, -6.089e-18),
    5: (-1.655792, -8.561e-10, -1.072e-10, -1.307e-14, -1.48e-17),
    9: (-27.86604, 2.701e-09, 7.241e-10, 1.455e-13, -1.516e-16),
    10: (2.923127, 1.398e-06, 2.932e-10, 6.441e-13, -1.491e-16),
    11: (0.391387, -3.605e-07, -2e-10, 5.406e-13, -1.133e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (84.9019, 8.0, 1.4915),  # 1
    (111.08697, 33.169216, None),
    (INF, 0.0, None),
    (-114.4248, 6.0, 1.4915),
    (-119.39778, 1.478004, None),  # 5
    (67.95746, 20.332182, 1.6),
    (-119.65643, 3.5, 1.64648),
    (-292.7793, 15.020598, None),
    (489.82938, 8.0, 1.4915),
    (-193.21574, 33.0, None),  # 10
    (-50.0, 3.5, 1.5),
    (-52.0, 9.0, 1.4392),
    (INF, 14.1, 1.5399),
    (-350.0, -0.35, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633757A/table-11")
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

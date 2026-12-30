"""Miniature camera lens, 2 elements, 3.496 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 2
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-2.8623, 0.045018, -0.0328, 0.064917, 0.021694, -0.03654, -0.01924, 0.033575, -0.0093497),
    2: (-0.49432, -0.013519, 0.097673, 0.16792, 0.15435, 0.024024, -0.016113, -0.074627, -0.0071457),
    3: (-0.46291, -0.015669, 0.019077, -0.027094, -0.028172, 0.16645, 0.046708, -0.11026, -0.037819),
    4: (-1.81849, 0.027577, -0.10761, -0.040127, -0.0095906, 0.10324, 0.0013059, -0.1164, 0.056422),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.863, 1.424, 1.5882),  # 1
    (0.878, 0.64, None),
    (14.865, 1.8, 1.51081),
    (-1.191, 3.442803, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7035018B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
print(json.dumps(out))

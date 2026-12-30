"""Miniature camera lens, 2 elements, 3.582 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-3.8304, 0.051141, -0.046602, 0.10395, 0.025686, -0.070754, -0.022701, 0.058308, -0.018145),
    2: (-0.70195, -0.02984, 0.10717, 0.23612, 0.15508, -0.0091903, -0.020684, -0.11611, -0.010287),
    3: (-0.46245, -0.013355, 0.023954, -0.038866, -0.028069, 0.17905, 0.047451, -0.11176, -0.038368),
    4: (-1.46025, 0.043872, -0.10987, -0.02369, -0.0095266, 0.095936, 0.00068305, -0.11766, 0.058342),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.826, 1.367, 1.5882),  # 1
    (0.905, 0.642, None),
    (22.53, 1.8, 1.51081),
    (-1.215, 3.477967, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7035018B2/embodiment-2")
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

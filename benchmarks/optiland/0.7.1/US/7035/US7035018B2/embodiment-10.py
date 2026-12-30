"""Miniature camera lens, 2 elements, 3.44 mm, f/2.8. Optiland 0.7.1.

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
    1: (-0.68976, 0.0, 0.012252, 0.0, 0.0065989, 0.0, -0.00085156, 0.0, 0.0),
    2: (-0.57835, 0.0, 0.043969, 0.0, -0.031032, 0.0, 0.012315, 0.0, 0.0),
    3: (-0.10543, -0.033934, 0.011795, 0.089719, -0.044529, -0.050655, 0.040216, 0.013023, -0.012253),
    4: (-3.8135, -0.040823, -0.068014, -0.031499, -0.0090281, 0.062662, 0.0020031, -0.044122, 0.017012),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.677, 1.4, 1.51081),  # 1
    (0.849, 0.74, None),
    (6.736, 2.5, 1.51081),
    (-1.32, 3.168173, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7035018B2/embodiment-10")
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

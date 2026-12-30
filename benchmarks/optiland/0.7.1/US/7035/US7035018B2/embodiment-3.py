"""Miniature camera lens, 2 elements, 3.511 mm, f/2.8. Optiland 0.7.1.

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
    1: (-3.4806, 0.044652, -0.042233, 0.08915, 0.0243, -0.058971, -0.021577, 0.04896, -0.014784),
    2: (-0.66693, -0.01693, 0.10489, 0.21199, 0.15427, -0.0031592, -0.019482, -0.10399, -0.0093179),
    3: (-0.46721, -0.0065629, 0.021026, -0.038065, -0.027992, 0.17587, 0.047165, -0.11334, -0.038551),
    4: (-1.57548, 0.039246, -0.10912, -0.030394, -0.0095139, 0.10001, 0.0010582, -0.11699, 0.057569),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.907, 1.446, 1.5882),  # 1
    (0.916, 0.64, None),
    (15.44, 1.8, 1.51081),
    (-1.202, 3.396263, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7035018B2/embodiment-3")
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

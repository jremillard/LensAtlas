"""Miniature camera lens, 2 elements, 3.502 mm, f/2.8. Optiland 0.7.1.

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
    1: (-2.6697, 0.077091, -0.04467, 0.040361, 0.030812, -0.021599, -0.02596, 0.036207, -0.01185),
    2: (-0.918723, 0.0022646, 0.084954, 0.29418, 0.17764, 0.23714, -0.00075347, 0.023446, -0.0013245),
    3: (-0.45929, -0.032058, 0.040273, 0.0056469, -0.032772, 0.12351, 0.04574, -0.079573, -0.030961),
    4: (-0.67999, 0.066189, -0.10887, 0.022345, -0.0059145, 0.079221, -0.0054006, -0.13107, 0.078518),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.755, 1.252, 1.51081),  # 1
    (0.765, 0.72, None),
    (14.255, 1.569, 1.51081),
    (-1.204, 3.866671, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7035018B2/embodiment-8")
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

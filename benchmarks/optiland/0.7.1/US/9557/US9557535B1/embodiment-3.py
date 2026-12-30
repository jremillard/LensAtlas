"""Miniature camera lens, 5 elements, 2.76 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (6.1862, -0.030154, 0.21252, 0.24079, -1.3773, 2.1388, -1.1471, 0.0),
    2: (-83.984, 0.17649, 0.48686, -1.2494, 1.8173, -0.87316, 0.051145, 0.0),
    4: (-22.419, 0.33718, 0.12687, -1.5094, 3.0783, -2.445, 0.0, 0.0),
    5: (-2.1326, -0.29827, 0.19651, -1.0484, 1.4575, -1.037, 0.0, 0.0),
    6: (-12.459, -0.68439, 0.56813, -1.9559, 2.863, -1.0905, 0.0, 0.0),
    7: (-67.666, -0.18669, -0.17278, 0.70708, -0.77236, 0.36501, 0.0, 0.0),
    8: (26.595, -0.058747, 0.2106, -0.75742, 1.9033, -2.5682, 1.7195, -0.46052),
    9: (-4.5051, -0.33126, 0.62861, -0.82805, 0.74788, -0.32147, 0.049417, 0.0),
    10: (-34.022, -0.23558, 0.040838, 0.085739, -0.10045, 0.058485, -0.016547, 0.0017758),
    11: (-4.8889, -0.17051, 0.10901, -0.05149, 0.014614, -0.0022402, 0.00012787, 3.1531e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.537, 0.24, 1.544),  # 1
    (-11.005, 0.098, None),
    (INF, -0.046, None),
    (2.419, 0.451, 1.544),
    (4.386, 0.278, None),  # 5
    (-17.632, 0.301, 1.639),
    (3.025, 0.086, None),
    (6.083, 1.089, 1.544),
    (-0.821, 0.282, None),
    (44.829, 0.355, 1.544),  # 10
    (0.826, 0.5, None),
    (INF, 0.21, 1.517),
    (INF, 0.267, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9557535B1/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))

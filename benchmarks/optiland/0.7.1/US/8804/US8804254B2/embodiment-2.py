"""Miniature camera lens, 5 elements, 5.341 mm, f/2.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.002279, 0.0002089, -3.171e-05, 1.976e-06, 0.0, 0.0),
    2: (-6.949, 0.008613, -0.008701, 0.003851, -0.000889, 8.473e-05, 0.0),
    3: (-2.962, 0.01432, -0.01304, 0.002813, 0.0005353, 0.0, 0.0),
    4: (-1.769, -0.02943, 0.01189, -0.005581, 0.001591, -0.0001348, 0.0),
    5: (0.0, -0.009245, 0.0003445, -0.0001385, -0.000127, 2.014e-05, 0.0),
    6: (0.0, -0.004303, 0.0003438, -0.000322, 0.0001584, 2.158e-07, 0.0),
    7: (-0.0473, 0.03379, -0.002298, -2.683e-06, 4.665e-05, -6.256e-06, 0.0),
    8: (-3.186, -0.001877, 0.002036, 9.968e-05, 3.777e-05, 1.468e-06, 8.955e-10),
    9: (-4.319, -0.01972, 0.001382, -3.083e-05, 0.0, 0.0, 0.0),
    10: (-4.809, -0.01105, 0.001382, -5.493e-05, 1.824e-06, -1.863e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-17.5772, 3.0061, 1.5346),  # 1
    (-2.8349, 0.4537, None),
    (4.4212, 0.5314, 1.634),
    (1.9843, 0.33, None),
    (5.1042, 0.7568, 1.5346),  # 5
    (-11.664, 1.6472, None),
    (-2.5235, 0.71, 1.5346),
    (-1.4436, 0.0342, None),
    (3.335, 0.8858, 1.5346),
    (1.3464, 0.75, None),  # 10
    (INF, 0.3, 1.5167),
    (INF, 0.9385, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8804254B2/embodiment-2")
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))

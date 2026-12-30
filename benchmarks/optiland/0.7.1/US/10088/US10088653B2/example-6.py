"""Miniature camera lens, 5 elements, 3.13 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.4637, 0.14444, 0.028303, 0.15099, -0.053288, -2.1196, 7.1098, -7.9509),
    2: (-1.9582, 0.044079, -0.40336, 2.7093, -11.08, 19.302, -8.7128, -13.731),
    3: (-765.6195, -0.074643, -1.387, 8.8838, -32.297, 42.932, 20.387, -86.639),
    4: (-12.6619, -0.26888, 0.22388, -1.478, 2.2985, -2.0891, -5.9371, 5.6348),
    5: (-1.4541, -0.36912, 0.96711, -2.6027, 3.4929, -6.5408, 5.4324, -1.3152),
    6: (-4.7413, -0.30348, 0.64859, -1.0067, 1.0233, -1.3629, 1.6177, -0.59749),
    7: (-12.2202, -0.15544, -0.32089, 1.2261, -3.2918, 5.0663, -4.2456, 1.4446),
    8: (-1.6138, -0.0098909, -0.15896, 0.14333, -0.053794, 0.0049543, 0.0073177, -0.0028283),
    9: (-247.1199, -0.77943, 0.68063, -0.31067, 0.084727, -0.013845, 0.0013193, -0.00012064),
    10: (-4.8332, -0.34877, 0.32328, -0.18556, 0.065793, -0.014104, 0.0016665, -8.3507e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.16, 0.3694, 1.5),  # 1
    (3.4848, 0.2632, None),
    (-13.0998, 0.3324, 1.54),
    (-2.4528, 0.1186, None),
    (-1.4621, 0.2207, 1.64),  # 5
    (-3.0542, 0.2765, None),
    (-15.7758, 0.8514, 1.54),
    (-1.1523, 0.1793, None),
    (4.5206, 0.3473, 1.54),
    (0.7353, 0.21, None),  # 10
    (INF, 0.21, 1.52),
    (INF, 0.5, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10088653B2/example-6")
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

"""Miniature camera lens, 5 elements, 3.893 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.017332, -0.007713, 0.071476, -0.19913, 0.34605, -0.38279, 0.25472, -0.081689),
    2: (-70.285, 0.0062353, -0.15752, 0.64614, -1.371, 1.6516, -1.0795, 0.291),
    3: (99.113, -0.011265, 0.10524, -0.027918, -0.062797, 0.067355, -0.0090306, -0.0015999),
    4: (27.402, -0.017125, 0.6662, -3.1838, 9.8114, -17.072, 15.581, -5.7884),
    5: (87.193, -0.17755, 0.33739, -1.752, 5.5378, -10.169, 9.8685, -3.8884),
    6: (4.726, -0.13716, 0.0043755, 0.15725, -0.39645, 0.42907, -0.18523, 0.019478),
    7: (7.2986, -0.077597, 0.068365, -0.075257, 0.061755, -0.024339, 0.0043999, -0.00030576),
    8: (-0.85794, 0.15213, -0.13681, 0.10533, -0.043231, 0.010707, -0.0015355, 8.6682e-05),
    9: (-9.6526, -0.073878, 0.027324, -0.0032885, 0.00023667, -5.6318e-05, 9.3774e-06, -5.0265e-07),
    10: (-12.741, -0.060798, 0.023219, -0.0078856, 0.0017404, -0.00023915, 1.8924e-05, -6.4868e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.37, 0.648, 1.5441),  # 1
    (6.464, 0.088, None),
    (-57.405, 0.216, 1.847),
    (7.345, 0.429, None),
    (-8.387, 0.257, 2.024),  # 5
    (-10.059, 0.413, None),
    (-6.215, 0.714, 1.5441),
    (-1.088, 0.332, None),
    (-2.647, 0.383, 1.5352),
    (1.842, 0.367, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.548, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10775587B2/embodiment-2")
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))

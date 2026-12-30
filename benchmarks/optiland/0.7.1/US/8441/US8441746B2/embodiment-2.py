"""Wide-angle lens, 6 elements, 1.42 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.071  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.2293, -0.0148254, 0.00646417, -0.000635613, -6.82952e-05, -2.98794e-15),
    4: (-11.1495, 0.03805, 0.0283858, -0.0526089, 0.024055, -2.96919e-15),
    6: (-80.0, 0.321876, -0.233397, 0.173257, -0.0372079, -2.96919e-15),
    7: (-14.8938, -0.164771, 0.0972067, 0.015797, 0.0409259, -2.96919e-15),
    8: (-9.67896, -0.115571, -0.0592601, -0.138754, -0.157663, -2.96919e-15),
    9: (-1.0574, -0.0591238, -0.0477129, 0.0732534, -0.072959, -2.96919e-15),
    10: (-1.8929, -0.0851472, 0.0542903, 0.0783195, -0.0298226, -2.96919e-15),
    11: (199.543, 0.0500027, 0.0243128, -0.0139712, -0.000945365, 0.0),
    12: (-10.8437, 0.00219775, -0.012719, 0.00635827, -0.000686662, 0.0),
    13: (-21.7061, -0.0949479, 0.0472332, -0.0179913, 0.0029647, -2.96919e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.124, 1.17, 1.804),  # 1
    (2.5, 2.449, None),
    (-5.6785, 2.9, 1.621),
    (-1.42899, 0.1, None),
    (INF, 0.016, None),  # 5
    (100.0, 0.45, 1.544),
    (1.21637, 0.132, None),
    (1.23409, 1.113, 1.53),
    (-0.93696, 0.106, None),
    (-0.67832, 0.346, 1.633),  # 10
    (18.5431, 0.285, None),
    (1.78713, 1.511, 1.544),
    (-2.69718, 0.3, None),
    (INF, 0.3, 1.516),
    (INF, 0.3, None),  # 15
    (INF, 0.4, 1.516),
    (INF, 0.303, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8441746B2/embodiment-2")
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))

"""Wide-angle lens, 7 elements, 1.56 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.077  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.0093315, -0.0004035, 1.0843e-05, -6.2591e-08, 0.0, 0.0, 0.0),
    2: (-2.3253, 0.020082, -0.0051038, 0.0014849, 0.0, 0.0, 0.0, 0.0),
    3: (-2.24, 0.062901, -0.04782, 0.010303, -0.00074433, 0.0, 0.0, 0.0),
    4: (0.7211, 0.097212, -0.026718, -0.028598, 0.010575, 0.0, 0.0, 0.0),
    7: (3.0096, -0.17959, 1.1341, -16.609, 109.65, -427.38, 877.94, -766.8),
    8: (-122.2463, -4.2467, 32.743, -173.64, 594.97, -1287.9, 1591.8, -855.43),
    9: (59.7435, -3.338, 26.528, -127.89, 391.38, -742.3, 795.41, -363.39),
    10: (166177.5216, -0.48963, 3.0508, -7.4645, 5.4586, 14.782, -34.646, 22.041),
    11: (-43.4203, -0.041119, 0.22275, -0.56075, 0.1544, 0.0, 0.0, 0.0),
    12: (21.0446, -0.16162, 0.29651, 0.19851, -0.76954, 0.59158, -0.12622, -0.014842),
    13: (-32.9651, -0.77326, 0.57914, 0.34397, -1.1324, 1.1888, -0.59218, 0.11225),
    14: (-0.3462, -0.75163, 0.85817, -0.88431, 0.6326, -0.29622, 0.079495, -0.0093032),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.1338, 0.5218, 1.54),  # 1
    (2.8505, 0.9372, None),
    (5.4713, 0.5235, 1.54),
    (2.0242, 0.5724, None),
    (3.8081, 0.9417, 1.73),  # 5
    (-9.7902, 0.6602, None),
    (1.7271, 0.6696, 1.55),
    (-3.0347, 0.025, None),
    (-5.8102, 0.28, 1.68),
    (300.9895, 0.177, None),  # 10
    (8.0765, 0.5482, 1.55),
    (-6.6253, 0.1272, None),
    (3.339, 0.5202, 1.54),
    (1.2659, 0.146, None),
    (INF, 0.21, 1.52),  # 15
    (INF, 0.64, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11940601B2/example-4")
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))

"""Wide-angle lens, 7 elements, 1.83 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-99.0, 0.025677, -2.1579, 57.252, -811.09, 6524.6, -29656.0, 70485.0, -67709.0, 0.0),
    4: (-7.1814, 1.7348, -34.466, 427.51, -3506.4, 17705.0, -53441.0, 86566.0, -56900.0, 0.0),
    5: (10.0504, 1.4816, -28.856, 289.76, -1729.7, 4612.1, 1908.1, -38642.0, 59632.0, 0.0),
    6: (9.6131, 0.28026, -4.8346, 35.662, -139.28, 340.35, -506.09, 254.89, 165.88, 0.0),
    7: (22.0417, -0.0064036, 0.079994, -14.571, 143.64, -587.34, 1240.5, -1349.4, 595.28, 0.0),
    8: (-8.4859, -0.0050583, 1.0013, -14.132, 74.51, -212.38, 345.89, -305.23, 112.53, 0.0),
    9: (63.0524, 0.27235, -3.1849, 24.512, -123.14, 398.86, -812.37, 1003.5, -689.14, 202.58),
    10: (-1.3383, 0.38185, -4.7965, 18.242, -15.82, -100.62, 381.6, -580.18, 421.19, -119.89),
    11: (-5.9309, 0.3736, -3.539, 22.523, -77.605, 159.26, -193.13, 127.84, -35.855, 0.0),
    12: (-8.3731, -0.17902, 3.1013, -13.064, 31.929, -48.748, 46.75, -25.664, 6.0658, 0.0),
    13: (-2.3596, -0.17225, -1.3815, 3.9256, -8.9391, 16.288, -20.176, 15.166, -6.1276, 1.0133),
    14: (-1.7599, -0.65539, 0.54248, -0.56424, 1.0713, -1.5718, 1.3486, -0.66336, 0.17524, -0.019347),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.2117, 0.18, 1.55),  # 1
    (-10.596, 0.0673, None),
    (-10.128, 0.2769, 1.55),
    (-1.311, 0.0215, None),
    (-2.3057, 0.18, 1.65),  # 5
    (-2.3314, 0.025, None),
    (7.8598, 0.18, 1.65),
    (1.3195, 0.1497, None),
    (14.3545, 0.5729, 1.55),
    (-0.808, 0.08, None),  # 10
    (-0.5882, 0.18, 1.65),
    (-0.7397, 0.025, None),
    (0.5289, 0.2403, 1.55),
    (0.3959, 0.4755, None),
    (INF, 0.2205, 1.52),  # 15
    (INF, 0.3972, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12196920B2/embodiment-1")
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

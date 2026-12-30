"""Miniature camera lens, 5 elements, 6.84 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.534, 0.013253, 0.023699, -0.028501, 0.017853, -0.0040314),
    3: (-13.473, 0.030077, 0.0047972, 0.014475, -0.01849, 0.0043565),
    4: (-10.132, 0.00070372, 0.11328, 0.0012346, -0.042655, 0.0088625),
    5: (5.18, -0.001921, 0.23799, -0.088055, 0.21447, -0.12702),
    6: (0.0, 0.2678, 0.018129, -0.017323, 0.037372, -0.021356),
    7: (10.037, 0.2766, -0.010291, -0.060955, 0.075235, -0.016521),
    8: (1.703, 0.026462, -0.012633, -0.00047724, -0.0032762, 0.0016551),
    9: (-1.456, 0.0057704, -0.018826, 0.0051593, -0.0029999, 0.00080685),
    10: (-6.511, -0.21699, 0.13692, -0.042629, 0.0068371, -0.00041415),
    11: (0.0, -0.1512, 0.086614, -0.023324, 0.0027361, -0.00011236),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.38, None),  # 1
    (1.5127, 0.919, 1.5148),
    (-13.3831, 0.029, None),
    (8.4411, 0.254, 1.63549),
    (2.6181, 0.426, None),  # 5
    (-17.9618, 0.265, 1.5345),
    (4.5841, 1.998, None),
    (-2.8827, 0.514, 1.63549),
    (-1.9771, 0.121, None),
    (-1.8665, 0.431, 1.5345),  # 10
    (-6.367, 0.538, None),
    (INF, 0.21, 1.5168),
    (INF, 0.2, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9402032B2/embodiment-300")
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))

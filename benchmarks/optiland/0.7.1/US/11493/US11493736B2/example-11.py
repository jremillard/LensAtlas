"""Miniature camera lens, 7 elements, 3.94 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.8782, 0.073774, -0.059697, 0.0, 0.0, 0.0, 0.0),
    3: (-0.6874, -0.042085, -0.026776, -0.021192, -0.0065579, 0.0, 0.0),
    4: (-0.0672, -0.0067462, -0.0031561, 0.0099081, 0.0, 0.0, 0.0),
    5: (-64.6348, -0.15073, 0.12189, 0.0, 0.0, 0.0, 0.0),
    6: (-2.6361, -0.16353, 0.055299, 0.0, 0.0, 0.0, 0.0),
    7: (-1.8832, -0.012448, -0.0014065, 0.0048013, 0.0, 0.0, 0.0),
    8: (-26.6579, -0.05972, 0.072738, 0.021479, -0.019119, 0.0, 0.0),
    9: (52.8105, -0.16118, 0.12209, -0.025034, 0.02335, 0.0, 0.0),
    10: (-82.9027, -0.0092503, -0.15476, 0.11495, -0.029179, 0.0, 0.0),
    11: (11.4824, 0.035935, -0.1524, 0.07282, -0.01121, 0.0, 0.0),
    12: (-85.3702, 0.23336, -0.25163, 0.15797, -0.080497, 0.022857, -0.0024587),
    13: (33.7538, 0.052499, -0.014017, -0.016945, 0.0068063, -0.00073307, 1.0696e-05),
    14: (-8.6512, -0.17444, 0.0083611, 0.019796, -0.0058624, 0.00066684, -2.7883e-05),
    15: (-4.5073, -0.083761, 0.013549, 0.00071489, -0.00062752, 8.2942e-05, -3.5198e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.1777, None),  # 1
    (1.7191, 0.2988, 1.54),
    (1.5023, 0.0895, None),
    (1.6562, 0.633, 1.55),
    (16.2904, 0.0481, None),  # 5
    (3.528, 0.2907, 1.67),
    (2.4832, 0.2904, None),
    (-8.6693, 0.2912, 1.54),
    (-8.8792, 0.1869, None),
    (4.3928, 0.3276, 1.67),  # 10
    (6.5859, 0.2941, None),
    (-13.7278, 0.5338, 1.55),
    (-14.4199, 0.1076, None),
    (1.8477, 0.6596, 1.54),
    (1.2004, 0.3183, None),  # 15
    (INF, 0.21, 1.52),
    (INF, 0.4043, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11493736B2/example-11")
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))

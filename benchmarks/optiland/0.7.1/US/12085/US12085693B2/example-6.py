"""Miniature camera lens, 6 elements, 1.22 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.06  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.8813, -0.0005118, 1.9127e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-0.1774, 0.0012235, -0.0098278, 0.0, 0.0, 0.0, 0.0),
    3: (-11.249, 0.0045198, 2.7472e-05, 0.0, 0.0, 0.0, 0.0),
    4: (1.7793, 0.17496, -0.039243, 0.0, 0.0, 0.0, 0.0),
    8: (-0.423, 0.00087315, -1.0572, 5.9127, -16.905, 14.503, 0.0),
    9: (-0.0091, 0.39381, -1.6635, 4.1152, -6.6907, 2.2468, 0.0),
    10: (-1.9649, 0.42454, -1.3171, 2.0226, -2.5066, 0.0, 0.0),
    11: (-91.8192, 0.1195, -0.037646, -0.091249, -0.051741, 4.9806e-29, 0.0),
    12: (-21.8519, 0.17216, -0.37902, 0.49725, -0.41001, 0.18106, -0.03348),
    13: (8.1008, -0.030309, 0.12582, -0.24607, 0.26178, -0.14476, 0.033125),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.9265, 0.9691, 1.55),  # 1
    (1.2854, 1.4074, None),
    (-2.2734, 0.4484, 1.55),
    (1.6025, 0.1465, None),
    (1.434, 1.1076, 1.75),  # 5
    (-6.2814, 0.047, None),
    (INF, 0.0388, None),
    (2.2281, 0.5515, 1.55),
    (-1.166, 0.0721, None),
    (-1.5344, 0.244, 1.67),  # 10
    (9.4652, 0.3464, None),
    (1.8362, 0.5314, 1.55),
    (11.6924, 1.484, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12085693B2/example-6")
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
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))

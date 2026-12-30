"""Folded mirror tele lens for a phone camera, 24.5 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00029882, 9.6686e-06, -1.109e-06, 8.969e-08, -4.302e-09, 1.2505e-10, -2.1479e-12, 2.0158e-14, -8.0755e-17),
    2: (0.0, -0.000822, -7.6322e-08, 1.3138e-06, -8.2141e-08, 2.9243e-09, -5.678e-11, 5.4307e-13, -1.9608e-15, 0.0),
    4: (0.63355, -0.00056827, 0.00015955, -1.8191e-05, 1.1276e-06, -4.0156e-08, 8.6093e-10, -1.1123e-11, 8.0872e-14, -2.5602e-16),
    5: (-0.19425, -0.00010691, 4.2839e-05, -4.7389e-06, 2.7817e-07, -9.5363e-09, 1.9831e-10, -2.4734e-12, 1.7045e-14, -4.9621e-17),
    6: (0.63355, -0.00056827, 0.00015955, -1.8191e-05, 1.1276e-06, -4.0156e-08, 8.6093e-10, -1.1123e-11, 8.0872e-14, -2.5602e-16),
    7: (0.0, -0.000822, -7.6322e-08, 1.3138e-06, -8.2141e-08, 2.9243e-09, -5.678e-11, 5.4307e-13, -1.9608e-15, 0.0),
    8: (-1.5551, 0.00040822, -0.0042586, 0.0055346, -0.0044716, 0.0022137, -0.00067402, 0.00012367, -1.2562e-05, 5.4315e-07),
    9: (0.0, -0.000822, -7.6322e-08, 1.3138e-06, -8.2141e-08, 2.9243e-09, -5.678e-11, 5.4307e-13, -1.9608e-15, 0.0),
    10: (0.0, -0.027155, 0.037329, -0.049331, 0.036312, -0.012371, 0.00016615, 0.001216, -0.00035054, 3.2072e-05),
    11: (0.0, -0.06147, 0.055202, -0.063484, 0.061757, -0.037418, 0.013538, -0.002796, 0.00028515, -9.2005e-06),
    12: (0.0, -0.28363, 0.26927, -0.21879, 0.17026, -0.10447, 0.04328, -0.011156, 0.0016124, -9.9629e-05),
    13: (0.0, -0.26983, 0.24864, -0.20038, 0.12624, -0.05805, 0.018177, -0.0036366, 0.00041781, -2.0987e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.23826, 3.56, 1.4959),  # 1
    (-135.80741, -0.466, None),
    (INF, 2.099, None),
    (-10.7194, 0.639, 1.4959),
    (-13.08165, -0.639, "mirror"),  # 5
    (-10.7194, -1.633, None),
    (-135.80741, -2.954, 1.4959),
    (-5.22435, 2.954, "mirror"),
    (-135.80741, 0.4, None),
    (5.16188, 0.819, 1.5346),  # 10
    (-14.42188, 0.542, None),
    (-7.59467, 0.538, 1.5346),
    (2.1501, 0.6, None),
    (INF, 0.21, 1.5168),
    (INF, 0.267, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11372220B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f3"] = focal_length(build(ROWS[9:13], first=10))
out["IH"] = None  # this program cannot calculate it
print(json.dumps(out))

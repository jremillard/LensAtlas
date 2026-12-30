"""Miniature camera lens, 5 elements, 2.25 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.09522, 0.016757, 0.58194, -1.7628, 3.6383, -0.92056, -0.37861, 0.0),
    3: (-76.454, -0.17299, 0.16672, 0.69807, -5.8876, 4.3154, -4.2399, 0.0),
    4: (-36.17, -0.89992, -0.30767, 1.557, -6.6527, -3.9434, 2.0224, 0.0),
    5: (-3.2324, -0.77072, 0.39234, -0.27935, -1.0855, -2.2411, 5.61, 0.0),
    6: (-90.0, -0.15682, -0.46353, -5.7721e-05, 1.2118, 1.0797, -1.9151, -0.87456),
    7: (-0.11168, -0.18683, 0.43304, -0.7846, 0.98774, 4.1051, -1.5666, 0.0),
    8: (-2.613, -0.40075, -0.53401, 1.8219, -0.98102, 1.6827, 2.4086, -4.7366),
    9: (-0.84914, 0.62296, -0.83557, 0.32282, 0.71473, 0.16955, -0.18946, 0.14139),
    10: (-7.4712, -0.50002, 0.10264, -0.12139, 0.017179, 0.11484, 0.17433, -0.14391),
    11: (-4.6025, -0.34424, 0.14975, -0.065869, 0.0079187, 0.0039141, 0.00068404, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.138, None),  # 1
    (1.104, 0.364, 1.535),
    (3.045, 0.104, None),
    (2.239, 0.22, 1.634),
    (1.393, 0.137, None),  # 5
    (-13.277, 0.459, 1.535),
    (-0.88, 0.166, None),
    (-0.477, 0.24, 1.614),
    (-0.654, 0.031, None),
    (0.824, 0.32, 1.535),  # 10
    (0.629, 0.4, None),
    (INF, 0.3, 1.517),
    (INF, 0.383, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9036274B2/embodiment-6")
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

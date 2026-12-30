"""Television zoom lens, 32 elements, 6.77225 to 175.5966 mm, f/1.57 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 42
EPD = 0.34  # no value depends on it

POSITIONS = {  # d24, d32, d41, d62
    1: (3.8824, 166.21613, 2.64167, 13.83226),
    2: (91.9197, 1.87046, 78.95004, 13.81751),
}


def rows(d24, d32, d41, d62):
    """Surfaces 1 to 62: radius, thickness, index."""
    return [
        (480.868, 4.3, 1.77082),  # 1
        (111.773, 33.567, None),
        (-622.678, 4.1, 1.74521),
        (1207.525, 11.815, None),
        (-293.527, 3.8, 1.73101),  # 5
        (629.655, 1.0, None),
        (308.211, 14.072, 1.80518),
        (-1473.091, 2.239, None),
        (2679.844, 3.6, 1.80518),
        (360.16, 1.746, None),  # 10
        (397.863, 20.841, 1.43875),
        (-243.62, 0.12, None),
        (-7202.86, 9.004, 1.43875),
        (-378.445, 33.758, None),
        (276.561, 18.98, 1.43387),  # 15
        (-331.983, 0.12, None),
        (240.342, 3.8, 1.69228),
        (132.014, 1.075, None),
        (138.379, 25.457, 1.43387),
        (-463.771, 0.12, None),  # 20
        (209.879, 14.045, 1.497),
        (-1767.147, 0.12, None),
        (121.524, 8.638, 1.497),
        (193.276, d24, None),
        (102.125, 2.0, 1.741),  # 25
        (42.476, 8.328, None),
        (-80.127, 2.0, 1.713),
        (266.901, 3.984, None),
        (-74.311, 2.0, 1.713),
        (80.541, 9.563, 1.80518),  # 30
        (-50.411, 2.008, 1.804),
        (497.377, d32, None),
        (2019.526, 4.644, 1.43875),
        (-150.9, 0.12, None),
        (406.075, 5.282, 1.43875),  # 35
        (-174.251, 0.12, None),
        (188.602, 2.0, 1.84666),
        (82.203, 10.095, 1.497),
        (-176.514, 0.12, None),
        (104.085, 6.693, 1.497),  # 40
        (-452.338, d41, None),
        (INF, 6.995, None),
        (-61.613, 2.016, 1.72916),
        (34.418, 6.752, 1.80518),
        (-116.903, 1.813, None),  # 45
        (-44.274, 3.906, 1.80518),
        (-32.659, 4.727, 1.804),
        (263.615, 3.419, None),
        (-117.88, 13.85, 1.717),
        (-46.668, 8.172, None),  # 50
        (255.733, 5.379, 1.883),
        (81.821, 0.125, None),
        (55.375, 9.133, 1.48749),
        (-78.633, 0.348, None),
        (111.309, 5.446, 1.80809),  # 55
        (31.863, 8.375, 1.497),
        (-94.51, 0.121, None),
        (63.24, 8.782, 1.48749),
        (2222.539, 0.0, None),
        (INF, 33.0, 1.60859),  # 60
        (INF, 13.2, 1.51633),
        (INF, d62, None),  # 62
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085069B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

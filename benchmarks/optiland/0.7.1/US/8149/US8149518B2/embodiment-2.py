"""Zoom lens, 26 elements, 9.3 to 930 mm, f/1.85 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 27
EPD = 0.47  # no value depends on it

POSITIONS = {  # d10, d17, d26, d51
    1: (2.59, 251.05, 3.0, 12.001456),
    2: (160.94, 41.38, 54.32, 11.999443),
    3: (170.04, 2.05, 84.55, 11.85389),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (-25323.4, -4.62067e-07, -2.00582e-10, 2.43884e-13),
    19: (5225.65, -4.02846e-08, 9.92927e-11, -6.38338e-15),
    25: (0.260804, -9.02514e-07, -6.49789e-11, -1.22294e-14),
}  # fmt: skip


def rows(d10, d17, d26, d51):
    """Surfaces 1 to 51: radius, thickness, index."""
    return [
        (-59209.87234, 6.0, 1.834),  # 1
        (348.86239, 2.0, None),
        (348.78552, 26.26582, 1.43387),
        (-506.50514, 19.75004, None),
        (345.41442, 19.98864, 1.43387),  # 5
        (-1654.74923, 0.25, None),
        (250.5507, 20.31789, 1.43387),
        (3783.83048, 0.25, None),
        (160.05543, 16.24182, 1.43875),
        (320.0122, d10, None),  # 10
        (2200.92214, 2.0, 2.0033),
        (42.00926, 7.68885, None),
        (-64.66888, 2.0, 1.882997),
        (46.08164, 10.69387, 1.92286),
        (-71.35208, 1.54288, None),  # 15
        (-55.60701, 2.0, 1.882997),
        (3069.16685, d17, None),
        (110.25935, 11.8879, 1.48749),
        (-4181.77385, 0.2, None),
        (99.22849, 14.51011, 1.59201),  # 20
        (-442.09371, 0.2, None),
        (111.45159, 2.5, 1.902),
        (57.1061, 20.81245, 1.43875),
        (-368.94975, 0.2, None),
        (92.42966, 9.41442, 1.48749),  # 25
        (-2013.64145, d26, None),
        (INF, 2.56087, None),
        (-157.95515, 1.4, 1.816),
        (30.2488, 0.2, None),
        (29.05671, 5.88736, 1.84666),  # 30
        (144.99676, 6.72196, None),
        (-50.20387, 1.4, 1.882997),
        (-413.49656, 3.11596, None),
        (-65.21705, 1.8, 1.754998),
        (67.77384, 3.34023, 1.84666),  # 35
        (168.45074, 3.03, None),
        (INF, 17.5842, 1.620411),
        (-53.91582, 5.63638, None),
        (1038.17812, 5.8816, 1.48749),
        (-54.55673, 0.2, None),  # 40
        (-274.77439, 1.6, 1.882997),
        (36.85598, 10.61465, 1.48749),
        (-43.84688, 0.2, None),
        (264.19125, 8.15403, 1.567322),
        (-30.08421, 1.6, 1.882997),  # 45
        (-1000.32815, 0.2, None),
        (57.42703, 8.08317, 1.48749),
        (-48.83156, 14.0, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.51633),  # 50
        (INF, d51, None),  # 51
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8149518B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

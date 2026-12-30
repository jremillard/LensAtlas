"""Zoom lens, 28 elements, 4.65 to 70 mm, f/1.86 to 3.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 38
EPD = 0.23  # no value depends on it

POSITIONS = {  # d21, d23, d32, d35, d37
    1: (1.0, 1.64, 40.15, 21.23, 8.82),
    2: (6.99, 46.01, 3.05, 13.79, 2.99),
    3: (7.44, 49.32, 3.18, 2.11, 10.78),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 1.89824e-05, 1.66699e-06, -3.19812e-07, 3.97834e-08, -2.13277e-09, 6.33138e-11, -1.4599e-12, 6.47897e-14, -3.44034e-15, 1.06423e-16, -1.53431e-18, 2.14372e-21, 1.86785e-22, -1.48668e-24),
    3: (0.0, -1.81162e-05, -3.5873e-07, 2.24449e-07, -3.95559e-08, 5.18668e-09, -5.25902e-10, 3.85e-11, -1.98706e-12, 6.40546e-14, -7.3662e-16, -2.92776e-17, 1.36899e-18, -2.2032e-20, 1.28157e-22),
    10: (0.0, -4.66744e-06, 1.28011e-06, -6.75467e-08, 1.58176e-08, -2.31123e-09, 2.03861e-10, -9.89999e-12, 1.60646e-13, 4.9886e-15, 7.94518e-18, -2.46231e-17, 1.18241e-18, -2.32811e-20, 1.74175e-22),
    36: (-2.89398, 0.0, -2.6616e-06, 0.0, 6.7052e-10, 0.0, -1.02571e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d23, d32, d35, d37):
    """Surfaces 1 to 54: radius, thickness, index."""
    return [
        (475.907, 2.5, 1.83481),  # 1
        (33.006, 17.18, None),
        (130.411, 2.0, 1.83481),
        (73.689, 11.2, None),
        (-113.7, 1.75, 1.8919),  # 5
        (-1198.361, 0.15, None),
        (90.419, 4.74, 1.95906),
        (305.511, 5.08, None),
        (205.636, 8.23, 1.59522),
        (-105.286, 5.14, None),  # 10
        (-319.741, 6.35, 1.43387),
        (-67.14, 1.42, None),
        (-53.955, 1.7, 1.7552),
        (-100.394, 0.18, None),
        (184.133, 1.7, 1.9165),  # 15
        (58.915, 14.13, 1.43875),
        (-87.47, 0.4, None),
        (-238.998, 6.38, 1.43387),
        (-70.373, 0.4, None),
        (123.551, 5.61, 1.76385),  # 20
        (-1248.7, d21, None),
        (588.638, 5.04, 1.59522),
        (-126.876, d23, None),
        (78.715, 0.7, 2.001),
        (16.851, 5.14, None),  # 25
        (-36.557, 0.7, 1.43875),
        (155.542, 1.6, None),
        (3827.478, 5.53, 1.85478),
        (-17.6, 0.65, 1.883),
        (132.977, 0.21, None),  # 30
        (37.312, 2.95, 1.64769),
        (-303.836, d32, None),
        (-31.012, 0.75, 1.72916),
        (54.664, 2.43, 1.84666),
        (-548.605, d35, None),  # 35
        (93.074, 6.66, 1.58913),
        (-45.565, d37, None),
        (INF, 1.0, None),
        (84.893, 5.58, 1.51742),
        (-52.761, 1.0, 1.83481),  # 40
        (2129.278, 35.5, None),
        (51.86, 5.59, 1.6398),
        (-57.848, 1.22, None),
        (-185.92, 0.85, 1.883),
        (25.593, 5.12, 1.48749),  # 45
        (-690.372, 0.2, None),
        (76.52, 7.38, 1.43875),
        (-21.384, 0.85, 2.001),
        (-54.724, 0.13, None),
        (154.436, 5.15, 1.48749),  # 50
        (-32.883, 4.0, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.5168),
        (INF, 7.45, None),  # 54
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11428912B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

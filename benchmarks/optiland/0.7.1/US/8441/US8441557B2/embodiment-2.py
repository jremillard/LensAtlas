"""Zoom lens, 13 elements, 2.315 to 62.952 mm, f/1.89 to 3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.12  # no value depends on it

POSITIONS = {  # d7, d13, d16, d20
    1: (0.957, 21.743, 6.194, 3.767),
    2: (14.847, 7.852, 2.795, 7.166),
    3: (21.871, 0.828, 7.959, 2.003),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00236, -0.000259, 1.66e-05, -3.92e-07),
    9: (0.0, 0.00225, -0.000214, 3.54e-06, 1.04e-06),
    15: (0.0, 0.000245, 1.39e-05, 1.86e-07, 2.59e-09),
    16: (0.0, 0.000446, 2.65e-05, 3.09e-07, 1.96e-08),
    17: (0.0, -0.000342, 9.04e-06, -3.72e-07, 7.49e-09),
    21: (0.0, -0.00281, 8.96e-05, 6.51e-05, -6.44e-06),
    22: (0.0, -0.00328, -0.000165, 0.000144, -1.34e-05),
    24: (0.0, 0.00245, 0.000123, -3e-05, 1.73e-06),
}  # fmt: skip


def rows(d7, d13, d16, d20):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-66.667, 0.85, 1.847),  # 1
        (39.659, 4.329, 1.593),
        (-51.988, 0.15, None),
        (60.473, 2.018, 1.773),
        (-136.857, 0.15, None),  # 5
        (24.67, 1.845, 1.911),
        (64.309, d7, None),
        (-21.277, 0.6, 1.806),
        (5.699, 1.579, None),
        (-7.692, 0.4, 1.911),  # 10
        (14.028, 0.267, None),
        (13.993, 1.348, 1.946),
        (-16.327, d13, None),
        (INF, 1.1, None),
        (10.133, 2.336, 1.801),  # 15
        (22.082, d16, None),
        (10.212, 1.8, 1.583),
        (INF, 0.676, 1.847),
        (8.315, 1.724, 1.697),
        (-15.187, d20, None),  # 20
        (18.269, 0.451, 1.851),
        (5.02, 1.922, None),
        (5.637, 2.464, 1.553),
        (-10.468, 0.949, None),
        (INF, 1.045, 1.552),  # 25
        (INF, 0.5, 1.517),
        (INF, 0.8, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8441557B2/embodiment-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

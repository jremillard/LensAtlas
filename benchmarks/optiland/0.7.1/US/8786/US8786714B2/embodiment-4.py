"""Zoom lens, 11 elements, 5.36 to 17.1 mm, f/1.441 to 2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.27  # no value depends on it

POSITIONS = {  # d3, d9, d19, d21, d25
    1: (1.11, 14.76, 4.6, 2.0, 0.6),
    2: (5.2, 5.74, 10.66, 1.56, 0.62),
    3: (10.5, 0.8, 13.2, 3.49, 0.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0, -0.0001274482, 1.487297e-06, -6.581816e-09, 0.0),
    5: (-0.851054, 4.882444e-05, -1.53328e-06, 6.000471e-08, 0.0),
    10: (1.150879, -0.0001090996, 2.897069e-08, 0.0, 0.0),
    11: (9.841687, 2.591487e-05, 1.026153e-06, 7.571405e-09, 0.0),
    18: (-0.973838, -0.0001193225, 0.0, 0.0, 0.0),
    19: (-0.965998, 0.0002962936, 0.0, 0.0, 0.0),
    20: (-3.668189, 0.0005619275, 1.053851e-06, -1.046949e-07, 6.007737e-09),
    21: (50.0, 0.0005266573, -7.631143e-06, 1.701526e-07, 3.556697e-09),
}  # fmt: skip


def rows(d3, d9, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (24.996, 0.8, 1.946),  # 1
        (17.515, 3.88, 1.883),
        (71.697, d3, None),
        (100.0, 1.0, 1.85),
        (5.516, 4.54, None),  # 5
        (-21.0, 0.6, 1.437),
        (32.589, 0.1, None),
        (17.519, 1.79, 2.003),
        (97.872, d9, None),
        (12.273, 2.29, 1.85),  # 10
        (-106.442, 0.1, None),
        (6.774, 2.65, 1.437),
        (38.754, 0.45, 1.847),
        (6.86, 1.76, None),
        (INF, 2.34, None),  # 15
        (-11.822, 0.5, 1.847),
        (-90.0, 0.1, None),
        (12.47, 2.0, 1.69),
        (-13.986, d19, None),
        (10.781, 2.5, 1.543),  # 20
        (123.916, d21, None),
        (INF, 0.3, 1.517),
        (INF, 0.5, None),
        (INF, 0.5, 1.517),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8786714B2/embodiment-4")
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

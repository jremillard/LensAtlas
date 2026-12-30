"""Projection zoom lens, 14 elements, 5.76 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20  # not given in the patent
EPD = 0.29  # no value depends on it

POSITIONS = {  # d14, d20, d30
    1: (3.76, 3.31, 0.1371222),
    2: (3.61, 3.47, 0.1486211),
    3: (4.29, 2.79, 0.1337185),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 1.2782e-05, -5.188e-09, 6.111e-14, 1.2163e-15, -4.8641e-19, 6.1636e-23, 2.0803e-28, -1.5008e-32, 1.0972e-35),
    2: (-3.13791, -4.4052e-06, 3.6435e-08, -3.4915e-11, 3.1234e-14, -6.1797e-17, 6.7928e-20, -1.3538e-23, 1.1499e-27, -6.9572e-31),
    5: (0.0, 5.7935e-06, 6.6393e-10, -1.2218e-11, -7.7292e-15, 7.7207e-19, 3.9049e-20, -6.9047e-24, 1.8264e-26, 6.4072e-29),
    6: (0.00176, 2.1791e-05, -6.6557e-08, -6.0931e-11, -1.2366e-13, -1.5351e-17, 1.0605e-18, -4.1268e-22, 5.0031e-24, -2.3351e-26),
    28: (-2.0599, 3.6035e-05, 3.6414e-07, -2.4268e-09, 1.6945e-11, -8.4467e-16, 3.9036e-21, -1.1916e-25, 0.0, 0.0),
}  # fmt: skip


def rows(d14, d20, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (-60.873, 6.5, 1.5247),  # 1
        (59.543, 17.6, None),
        (50.005, 1.5, 1.9229),
        (31.127, 3.5, None),
        (39.567, 1.6, 1.5247),  # 5
        (19.552, 17.7, None),
        (-57.001, 7.3, 1.7725),
        (-98.785, 1.4, None),
        (846.309, 5.5, 1.7174),
        (-93.668, 1.3, None),  # 10
        (-66.399, 7.6, 1.713),
        (37.689, 2.0, None),
        (36.302, 9.5, 1.7135),
        (-102.499, d14, None),
        (25.387, 1.9, 1.7725),  # 15
        (14.95, 2.5, None),
        (27.799, 5.9, 1.699),
        (INF, 1.5, None),
        (-35.325, 10.1, 1.497),
        (-21.04, d20, None),  # 20
        (INF, 3.6, None),
        (-19.126, 1.5, 1.834),
        (-176.595, 0.3, None),
        (23.02, 5.0, 1.497),
        (-29.553, 0.5, None),  # 25
        (32.583, 1.5, 1.9229),
        (18.038, 8.4, 1.5168),
        (-24.818, 24.0, None),
        (INF, 1.1, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864175B2/example-1")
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

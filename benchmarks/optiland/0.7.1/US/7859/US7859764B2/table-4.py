"""Zoom lens, 5 elements, 4.25 to 11.68 mm, f/3.35 to 5.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d9
    1: (9.219, 2.51),
    2: (3.033, 6.159),
    3: (0.901, 9.588),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.00134, 0.000304, -1.58e-05, -2.04e-07, 4.16e-08, -8.89e-10),
    2: (0.0, -0.00594, -8.8e-05, 0.000123, -1.73e-05, 6.06e-07, -5.66e-09),
    3: (0.0, -0.00192, -0.000398, 4.43e-05, 4.47e-06, -9.94e-07, 3.82e-08),
    4: (0.0, -0.00125, -0.000506, 9.02e-05, -6.34e-06, 5.21e-08, 4.68e-09),
    6: (0.0, -0.00245, -0.00167, 0.00185, -0.00123, 0.000367, -4.17e-05),
    7: (0.0, 0.0118, -0.000549, -0.000437, 3.16e-05, 4.01e-05, -7.46e-06),
    8: (0.0, 0.00402, -0.000531, 0.00142, -0.00132, 0.000479, -5.54e-05),
    9: (0.0, 0.00451, 0.00124, 0.00158, -0.00118, 0.000328, -6.91e-06),
    10: (0.0, 0.00671, -0.00149, 0.000386, -5.23e-05, 3.41e-06, -8e-08),
    11: (0.0, 0.0104, -0.00206, 0.000445, -4.18e-05, 5.49e-07, 9.29e-08),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-14.169, 0.8, 1.53048),  # 1
        (3.402, 1.646, None),
        (9.74, 1.43, 1.5834),
        (-76.843, d4, None),
        (INF, 0.0, None),  # 5
        (3.023, 2.368, 1.53048),
        (-3.666, 0.329, None),
        (-6.703, 1.463, 1.80542),
        (5.672, d9, None),
        (11.301, 1.347, 1.5834),  # 10
        (179.687, 2.365, None),
        (INF, 0.3, 1.5168),
        (INF, 0.54, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7859764B2/table-4")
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

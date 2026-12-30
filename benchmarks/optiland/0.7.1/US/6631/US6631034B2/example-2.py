"""Zoom lens, 14 elements, 14.376 to 139.388 mm, f/3.57 to 4.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d13, d17, d20, d25
    1: (0.97, 10.453, 1.273, 19.3, 38.184929),
    2: (15.778, 7.129, 21.838, 3.606, 46.635749),
    3: (39.992, 1.21, 23.309, 0.958, 41.431668),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.2062e-05, -4.9756e-08, 4.353e-10, 0.0),
    8: (0.0, 2.3875e-05, -7.6468e-08, -1.0527e-09, -1.1541e-11),
    15: (0.0, -5.1244e-05, 6.2498e-08, 7.3532e-10, -1.1174e-11),
    24: (0.0, -1.3406e-05, 1.1307e-08, -3.6329e-11, 1.0256e-13),
    25: (0.0, 9.6391e-06, 7.7181e-09, -4.4855e-11, 1.5297e-13),
}  # fmt: skip


def rows(d5, d13, d17, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (74.612, 1.6, 1.80518),  # 1
        (47.537, 8.9, 1.497),
        (-911.563, 0.11, None),
        (46.118, 5.35, 1.603),
        (159.851, d5, None),  # 5
        (28.606, 0.9, 1.7725),
        (10.687, 5.378, None),
        (-33.696, 0.7, 1.7725),
        (27.451, 0.1, None),
        (17.603, 5.01, 1.84666),  # 10
        (-194.977, 1.277, None),
        (-28.639, 1.433, 1.6968),
        (47.839, d13, None),
        (INF, 0.6, None),
        (22.954, 3.3, 1.497),  # 15
        (-12.112, 0.55, 1.74077),
        (-16.744, d17, None),
        (-29.364, 1.95, 1.84666),
        (-17.758, 0.7, 1.741),
        (94.97, d20, None),  # 20
        (59.891, 7.0, 1.6968),
        (-30.051, 0.7, 1.76182),
        (1176.038, 0.1, None),
        (38.852, 7.35, 1.497),
        (-27.714, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6631034B2/example-2")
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

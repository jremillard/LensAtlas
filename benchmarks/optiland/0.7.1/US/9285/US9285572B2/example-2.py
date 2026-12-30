"""Zoom lens, 16 elements, 1 to 22.11 mm, f/1.66 to 3.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d23, d28
    1: (0.21, 9.84, 2.49, 0.47),
    2: (7.3, 2.75, 0.92, 2.04),
    3: (9.65, 0.4, 1.9, 1.06),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    27: (-2.3469852, -4.1842738e-06, -0.0071322915, 0.014219953, -0.010345866, -0.0071946305, 0.010468983, 0.0011055936, -0.0053301334, 0.0015592912, 1.8406481e-06, 0.00051587891, -0.00044827065, 0.00012059643, -1.0328974e-05),
    28: (-7.1337841, -4.4672777e-05, -0.0075080429, 0.0047852675, 0.0049664059, -0.025233431, 0.032128565, -0.015903494, -0.0042481828, 0.0099538009, -0.0039645171, -0.0013832061, 0.0018192242, -0.00063449385, 7.9408898e-05),
}  # fmt: skip


def rows(d7, d14, d23, d28):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (34.9313, 0.53, 1.80518),  # 1
        (12.2355, 2.21, 1.497),
        (-307.8411, 0.02, None),
        (21.5205, 0.99, 1.497),
        (160.8892, 0.02, None),  # 5
        (10.0527, 1.23, 1.804),
        (29.7501, d7, None),
        (14.7192, 0.19, 1.883),
        (1.841, 1.05, None),
        (-6.2824, 0.17, 1.883),  # 10
        (8.7871, 0.02, None),
        (3.9476, 1.06, 1.80518),
        (-3.6193, 0.18, 1.83481),
        (46.1323, d14, None),
        (INF, 1.18, None),  # 15
        (6.005, 0.19, 1.83481),
        (3.0344, 0.76, 1.62588),
        (15.8013, 0.7, None),
        (9.8091, 0.33, 1.73077),
        (18.9491, 0.02, None),  # 20
        (8.6106, 0.21, 1.83481),
        (4.4395, 0.63, 1.497),
        (37.1935, d23, None),
        (5.0131, 0.66, 1.54072),
        (-185.6386, 0.19, 1.92286),  # 25
        (7.6413, 0.19, None),
        (6.2265, 0.77, 1.56867),
        (-5.2528, d28, None),
        (INF, 5.67, 1.51632),
        (INF, 0.0, 1.51632),  # 30
        (INF, 0.61, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9285572B2/example-2")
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

"""Zoom lens, 12 elements, 9.04 to 42.68 mm, f/2.06 to 4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.45  # no value depends on it

POSITIONS = {  # d3, d9, d10, d18, d22, d24
    1: (0.31, 13.19, 5.94, 0.79, 2.15, 7.392295),
    2: (5.84, 5.06, 3.4, 1.21, 1.46, 14.195152),
    3: (19.8, 0.7, 0.86, 2.36, 0.8, 20.219895),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.28641e-06, 1.21491e-07, -1.31342e-08, 1.25681e-10),
    11: (0.0, -0.000107907, 1.16792e-06, 0.0, 0.0),
    12: (0.0, -1.76924e-05, 1.6499e-06, -8.50384e-10, -1.53185e-11),
    20: (0.0, 9.64784e-05, 3.89331e-07, 1.27553e-09, -2.48616e-10),
}  # fmt: skip


def rows(d3, d9, d10, d18, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (31.296, 0.85, 1.94595),  # 1
        (23.955, 3.11, 1.8042),
        (106.557, d3, None),
        (57.646, 0.67, 1.7725),
        (9.143, 5.81, None),  # 5
        (-17.113, 0.4, 1.76802),
        (2352.44, 0.1, None),
        (45.462, 1.14, 1.95906),
        (-128.137, d9, None),
        (INF, d10, None),  # 10
        (14.583, 2.86, 1.76802),
        (-47.081, 1.06, None),
        (14.632, 1.59, 1.83481),
        (65.33, 0.45, 1.85478),
        (8.902, 3.16, None),  # 15
        (INF, 1.17, None),
        (25.593, 4.0, 1.497),
        (-10.938, d18, None),
        (-25.901, 0.4, 1.83621),
        (43.886, 2.32, None),  # 20
        (17.379, 2.49, 1.60656),
        (-65.776, d22, None),
        (-121.548, 0.65, 1.60935),
        (24.758, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9678408B2/example-2")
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

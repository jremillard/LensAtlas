"""Zoom lens, 19 elements, 4.3 to 168.08 mm, f/1.64 to 4.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 27
EPD = 0.21  # no value depends on it

POSITIONS = {  # d8, d16, d27, d30, d33
    1: (0.65, 59.74, 2.06, 2.34, 5.417181),
    2: (38.37, 12.17, 9.17, 5.09, 5.421475),
    3: (46.65, 1.8, 6.01, 10.33, 5.415706),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-0.434602, 1.3041e-06, 1.65807e-07, -8.55378e-09, -7.6458e-12),
    20: (0.0, 7.32377e-05, 7.04172e-07, -2.00763e-08, 1.62997e-10),
}  # fmt: skip


def rows(d8, d16, d27, d30, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (94.127, 1.48, 1.804),  # 1
        (42.052, 8.35, 1.497),
        (505.514, 0.15, None),
        (96.024, 1.32, 1.6968),
        (39.588, 6.86, 1.497),  # 5
        (-7434.903, 0.15, None),
        (36.783, 6.11, 1.497),
        (1136.101, d8, None),
        (92.217, 0.72, 1.83481),
        (8.606, 4.84, None),  # 10
        (-47.246, 0.52, 1.7725),
        (27.79, 3.04, None),
        (-14.754, 0.51, 1.6968),
        (-86.36, 0.1, None),
        (59.602, 3.2, 1.85478),  # 15
        (-23.483, d16, None),
        (13.038, 6.68, 1.497),
        (139.459, 1.24, None),
        (14.135, 2.71, 1.62263),
        (27.926, 1.06, None),  # 20
        (120.076, 0.6, 1.74951),
        (10.007, 5.21, 1.497),
        (-42.195, 0.15, None),
        (22.344, 3.5, 1.497),
        (-10.985, 0.5, 1.713),  # 25
        (-60.372, 0.15, None),
        (INF, d27, None),
        (-81.206, 1.76, 1.95906),
        (-10.451, 0.5, 1.91082),
        (9.188, d30, None),  # 30
        (11.778, 4.2, 1.60311),
        (-6.99, 0.5, 1.85478),
        (-12.534, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11391932B2/example-4")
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

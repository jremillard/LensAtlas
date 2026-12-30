"""Zoom lens, 5 elements, 4.50 to 12.36 mm, f/3.40 to 5.90. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9
    1: (9.609, 4.522),
    2: (3.119, 8.1),
    3: (0.899, 11.462),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.00196, 0.000323, -1.59e-05, -2.64e-07, 4.49e-08, -9.39e-10),
    2: (0.0, -0.0049, -0.000109, 0.000108, -1.52e-05, 5.09e-07, -2.75e-09),
    3: (0.0, -0.000782, -0.000318, 3.34e-05, 5.06e-06, -9.75e-07, 3.5e-08),
    4: (0.0, -0.000666, -0.000455, 9.02e-05, -6.65e-06, 2.61e-08, 6.75e-09),
    6: (0.0, -0.000933, -0.00147, 0.0019, -0.00124, 0.000367, -4.12e-05),
    7: (0.0, 0.0119, -0.000263, -0.000389, 2.54e-05, 6.21e-05, -1.55e-05),
    8: (0.0, 0.0076, -0.000138, 0.00157, -0.00144, 0.000484, -5.54e-05),
    9: (0.0, 0.00314, 0.00189, 0.0017, -0.00134, 0.000328, -6.91e-06),
    10: (0.0, 0.00141, -0.00149, 0.00048, -5.83e-05, 3.08e-06, -5.58e-08),
    11: (0.0, 0.00571, -0.00324, 0.00075, -5.41e-05, -3.69e-07, 1.25e-07),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-20.561, 0.8, 1.53048),  # 1
        (3.465, 1.634, None),
        (9.74, 1.42, 1.5834),
        (-650.837, d4, None),
        (INF, 0.0, None),  # 5
        (3.402, 3.156, 1.58913),
        (-3.501, 0.239, None),
        (-3.676, 0.917, 1.5834),
        (5.112, d9, None),
        (13.809, 1.494, 1.5834),  # 10
        (-21.034, 0.868, None),
        (INF, 0.3, 1.5168),
        (INF, 0.54, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7859764B2/table-6")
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

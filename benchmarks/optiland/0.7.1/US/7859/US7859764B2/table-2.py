"""Zoom lens, 5 elements, 4.19 to 11.51 mm, f/3.29 to 5.90. Optiland 0.7.1.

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
    1: (8.213, 2.594),
    2: (2.765, 5.975),
    3: (0.9, 9.144),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.00186, 0.000337, -1.61e-05, -2.76e-07, 4.51e-08, -9.37e-10),
    2: (0.0, -0.00583, -8.8e-05, 0.000109, -1.64e-05, 6.26e-07, -1.13e-08),
    3: (0.0, -0.00191, -0.000445, 3.88e-05, 4.5e-06, -1.05e-06, 4.37e-08),
    4: (0.0, -0.00166, -0.000502, 8.43e-05, -6.47e-06, 5.94e-08, 6.29e-09),
    6: (0.0, -0.00205, -0.0015, 0.00182, -0.00122, 0.000378, -4.45e-05),
    7: (0.0, 0.00881, -0.000832, -0.0003, 1.61e-05, 4.68e-05, -8.18e-06),
    8: (0.0, 0.00497, -0.00207, 0.00141, -0.00118, 0.000472, -5.54e-05),
    9: (0.0, 0.0055, -0.000214, 0.00174, -0.00117, 0.000328, -6.91e-06),
    10: (0.0, 0.00523, -0.00139, 0.000425, -5.61e-05, 3.48e-06, -7.89e-08),
    11: (0.0, 0.0097, -0.00251, 0.000554, -3.79e-05, -9.94e-07, 1.61e-07),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-17.308, 0.6, 1.53048),  # 1
        (3.302, 1.628, None),
        (9.74, 1.297, 1.5834),
        (-711.894, d4, None),
        (INF, 0.0, None),  # 5
        (3.445, 2.937, 1.58913),
        (-4.211, 0.555, None),
        (-7.737, 1.245, 1.80542),
        (5.366, d9, None),
        (13.711, 1.424, 1.5834),  # 10
        (-35.05, 1.468, None),
        (INF, 0.3, 1.5168),
        (INF, 0.54, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7859764B2/table-2")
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

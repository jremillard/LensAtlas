"""Zoom lens, 18 elements, 6.49 to 94.07 mm, f/1.65 to 4.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d15, d16, d27, d30, d33
    1: (1.0, 41.79, 11.99, 2.52, 2.12, 5.05323),
    2: (33.64, 9.16, 4.16, 3.41, 9.06, 5.03135),
    3: (40.8, 1.99, 1.4, 2.59, 12.64, 5.040967),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-1.2019, 2.45902e-05, 1.4483e-07, -4.63444e-10),
    20: (0.0, 0.000156539, -3.06033e-07, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d27, d30, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (265.987, 1.6, 1.83481),  # 1
        (49.247, 4.85, 1.497),
        (-282.143, 0.15, None),
        (49.911, 3.92, 1.497),
        (4720.766, 0.1, None),  # 5
        (38.999, 3.05, 1.497),
        (84.947, d7, None),
        (21.337, 0.8, 1.83481),
        (12.985, 2.91, None),
        (98.809, 0.6, 1.804),  # 10
        (15.404, 3.02, None),
        (-30.355, 0.6, 1.7725),
        (5366.957, 6.75, None),
        (56.802, 2.23, 1.95906),
        (-1016.384, d15, None),  # 15
        (INF, d16, None),
        (13.506, 4.21, 1.497),
        (86.78, 2.13, None),
        (12.817, 4.66, 1.497),
        (-33.522, 0.5, None),  # 20
        (-33.493, 0.7, 1.83481),
        (16.492, 0.54, None),
        (29.446, 0.6, 1.804),
        (19.989, 3.52, 1.497),
        (-15.476, 0.14, None),  # 25
        (15.761, 2.27, 1.497),
        (-110.714, d27, None),
        (-58.757, 1.11, 1.95906),
        (-18.156, 0.4, 1.90525),
        (6.916, d30, None),  # 30
        (17.619, 0.6, 1.84666),
        (9.545, 3.37, 1.71999),
        (-15.246, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11762177B2/example-6")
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

"""Zoom lens, 13 elements, 46.064 to 244.27 mm, f/4.502 to 5.801. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d20, d23
    1: (1.957, 25.449, 20.739, 24.396751),
    2: (41.943, 6.685, 14.488, 29.678828),
    3: (61.946, 3.282, 1.998, 56.297855),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -2.1742e-05, -3.1752e-07, -5.7716e-09, -6.71e-11),
    15: (0.0, 1.204e-05, -2.5037e-07, -6.9898e-09, -4.6936e-11),
}  # fmt: skip


def rows(d5, d9, d20, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (109.401, 3.545, 1.48749),  # 1
        (848.396, 0.1, None),
        (53.797, 1.2, 1.84666),
        (42.478, 5.772, 1.497),
        (285.669, d5, None),  # 5
        (-3956.181, 0.8, 1.83481),
        (20.081, 1.225, None),
        (22.982, 1.922, 1.84666),
        (55.718, d9, None),
        (INF, 3.32, None),  # 10
        (-63.156, 0.81, 1.8061),
        (14.56, 2.11, 1.84666),
        (53.114, 2.0, None),
        (39.495, 1.631, 1.58313),
        (-223.806, 8.117, None),  # 15
        (76.03, 0.8, 1.84666),
        (29.942, 3.34, 1.497),
        (-26.869, 0.4, None),
        (91.632, 2.465, 1.497),
        (-31.521, d20, None),  # 20
        (-938.439, 1.8, 1.92286),
        (-29.827, 0.81, 1.83481),
        (22.541, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9720214B2/example-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

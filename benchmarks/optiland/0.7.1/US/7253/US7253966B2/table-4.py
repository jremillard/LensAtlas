"""Zoom lens, 9 elements, 18.50 to 53.30 mm, f/3.5 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.92  # no value depends on it

POSITIONS = {  # d10, d19
    1: (39.0, 37.410674),
    2: (2.0, 74.974282),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -2.1102e-05, 2.74e-08, -9.2284e-10, 5.2448e-12, -1.2658e-14),
}  # fmt: skip


def rows(d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (407.941, 3.06, 1.69895),  # 1
        (-407.941, 0.1, None),
        (48.376, 1.2, 1.7859),
        (16.417, 8.72, None),
        (1198.213, 1.0, 1.6968),  # 5
        (21.285, 2.09, None),
        (32.387, 4.97, 1.6727),
        (-159.85, 0.2, None),
        (67.012, 1.9, 1.52538),
        (69.759, d10, None),  # 10
        (INF, 0.6, None),
        (53.885, 3.38, 1.58913),
        (-90.697, 1.33, None),
        (18.647, 4.68, 1.51633),
        (3977.679, 2.34, None),  # 15
        (-50.466, 6.0, 1.6727),
        (17.241, 1.05, None),
        (37.628, 5.27, 1.51742),
        (-24.635, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7253966B2/table-4")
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
print(json.dumps(out))

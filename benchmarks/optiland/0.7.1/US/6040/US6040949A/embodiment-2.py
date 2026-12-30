"""Zoom lens, 4 elements, 2.9 to 7.1 mm, f/2.9 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.15  # no value depends on it

POSITIONS = {  # d2, d4, d9
    1: (18.6987, 1.9525, 3.064708),
    2: (11.0862, 11.0796, 1.549087),
    3: (9.2211, 11.4282, 3.065669),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.699242, -0.0062188, 0.00060058, -1.9298e-05, 2.502e-07),
    2: (-0.340487, -0.0093008, 0.0, 3.2687e-05, 8.4709e-06),
    3: (-5.939529, -0.00010246, 5.4772e-05, -4.0461e-06, 9.4945e-08),
}  # fmt: skip


def rows(d2, d4, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (12.6485, 1.2, 1.49023),  # 1
        (2.5308, d2, None),
        (10.7056, 2.7187, 1.49023),
        (-8.6626, d4, None),
        (6.4854, 3.4, 1.62299),  # 5
        (-6.1834, 0.95, 1.84667),
        (12.7245, 2.0, None),
        (INF, 0.55, 1.51633),
        (INF, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6040949A/embodiment-2")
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

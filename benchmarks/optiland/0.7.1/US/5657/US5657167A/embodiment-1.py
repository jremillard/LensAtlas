"""Zoom lens for compact cameras, 2 elements, 26 to 34 mm, f/9.6 to 11.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (5.718, 26.7),
    2: (1.5, 30.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-11.1246, 0.0010936, -2.7739e-05, 6.706e-07, -6.6345e-09),
    3: (0.72597, -0.00043993, 0.0001149, -1.3634e-05, 3.9273e-07),
    4: (1.14113, 0.0029339, 0.0012123, -5.6711e-05, 1.4669e-05),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 4: radius, thickness, index."""
    return [
        (65.325, 1.5, 1.49116),  # 1
        (11.845, d2, None),
        (3.848, 2.0, 1.49116),
        (6.376, d4, None),  # 4
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5657167A/embodiment-1")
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

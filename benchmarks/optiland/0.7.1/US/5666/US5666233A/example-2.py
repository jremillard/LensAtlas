"""Zoom lens, 6 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (15.327, 7.8),
    2: (7.267, 30.0),
    3: (2.429, 66.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -7.5532e-05, -2.8491e-07, -4.3461e-09, 3.8288e-11),
    9: (0.0, 2.5091e-05, 1.9124e-07, -3.6975e-11, -3.5144e-12),
    11: (0.0, 1.477e-05, -7.4548e-08, 1.0298e-09, 0.0),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (46.59, 2.0, 1.49241),  # 1
        (43.855, 3.0, None),
        (-132.968, 2.1, 1.80518),
        (72.436, 7.7, 1.51633),
        (-23.218, 0.2, None),  # 5
        (-54.077, 2.4, 1.60311),
        (-19.279, 1.0, None),
        (INF, d8, None),
        (-92.172, 3.0, 1.5927),
        (-30.01, 5.1, None),  # 10
        (-12.96, 1.8, 1.741),
        (-386.119, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666233A/example-2")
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

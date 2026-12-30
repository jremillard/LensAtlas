"""Zoom lens, 11 elements, 39.3 to 160.05 mm, f/4.5 to 12.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19
    1: (3.55, 16.38, 9.352166),
    2: (20.85, 5.51, 49.996107),
    3: (27.02, 2.3, 81.934747),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 4.9305e-05, -4.0046e-08, 1.0096e-09),
    15: (0.0, 3.2289e-05, -4.9356e-08, 1.4358e-09),
}  # fmt: skip


def rows(d5, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-31.543, 1.5, 1.7432),  # 1
        (51.477, 4.39, 1.48749),
        (-23.584, 0.1, None),
        (32.049, 2.81, 1.48749),
        (-307.465, d5, None),  # 5
        (-15.12, 1.5, 1.83481),
        (14.859, 2.74, 1.84666),
        (106.935, 0.1, None),
        (21.309, 2.6, 1.84666),
        (12.807, 2.58, 1.60311),  # 10
        (-37.38, 0.1, None),
        (81.734, 2.71, 1.58913),
        (-18.383, 1.0, None),
        (INF, d14, None),
        (-46.612, 2.03, 1.58547),  # 15
        (-26.197, 5.33, None),
        (-13.55, 1.5, 1.804),
        (60.033, 2.42, 1.80518),
        (-275.447, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793535A/embodiment-2")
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

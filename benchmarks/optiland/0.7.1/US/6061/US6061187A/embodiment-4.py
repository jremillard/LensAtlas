"""Zoom lens, 11 elements, 39.506 to 173.006 mm, f/4.6 to 12.63. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16, d21
    1: (2.85, 14.9473, 7.708),
    2: (14.97824, 2.6402, 91.007),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-4.34261506, -7.273661305199e-05, 2.361026984804e-07, -8.086363613068e-10),
    17: (-27.81007021, -5.846720309966e-05, 4.539841373181e-07, -1.965565496041e-09),
}  # fmt: skip


def rows(d6, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-32.37, 1.0, 1.835),  # 1
        (428.811, 0.1, None),
        (69.941, 4.0, 1.48749),
        (-29.131, 0.1, None),
        (28.916, 3.56, 1.497),  # 5
        (-1379.189, d6, None),
        (-23.013, 1.82, 1.835),
        (12.671, 3.5, 1.7552),
        (-42.632, 1.21, None),
        (INF, 0.0, None),  # 10
        (56.635, 6.56, 1.5168),
        (-12.839, 1.16, 1.84666),
        (-33.525, 0.45, None),
        (-714.912, 3.0, 1.62299),
        (-18.07, 1.2, None),  # 15
        (INF, d16, None),
        (-36.695, 3.12, 1.81474),
        (-13.992, 1.0, 1.497),
        (49.871, 5.07, None),
        (-12.507, 1.2, 1.8042),  # 20
        (-31.129, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6061187A/embodiment-4")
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

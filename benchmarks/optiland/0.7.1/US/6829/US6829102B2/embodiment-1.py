"""Zoom lens, 6 elements, 5.8 to 14.159 mm, f/2.81 to 4.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (14.12, 1.563, 4.712, 1.933207),
    2: (4.79, 9.12, 4.022, 1.932668),
    3: (1.7, 15.52, 3.09, 1.933039),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.83389, -2.39153e-05, 5.82936e-06, -2.27984e-07, 3.1235e-09),
    3: (0.14308, 6.13477e-06, 7.36155e-07, -4.44635e-08, 8.38997e-10),
    6: (-0.36782, -7.15076e-05, -1.86198e-06, 1.8104e-07, -6.28811e-09),
    11: (-0.41879, -9.75228e-05, 4.51237e-06, -1.51236e-07, 2.37344e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (89.052, 1.54, 1.773),  # 1
        (5.488, 2.96, None),
        (13.481, 3.33, 1.847),
        (46.348, d4, None),
        (INF, 1.0, None),  # 5
        (8.54, 4.0, 1.83369),
        (-19.184, 2.23, 1.78376),
        (7.311, 0.72, None),
        (24.627, 1.76, 1.62797),
        (-13.316, d10, None),  # 10
        (16.333, 1.93, 1.487),
        (-142.046, d12, None),
        (INF, 3.25, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829102B2/embodiment-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

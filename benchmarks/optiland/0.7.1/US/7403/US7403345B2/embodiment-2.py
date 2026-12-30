"""Zoom lens, 8 elements, 6.42 to 18.48952 mm, f/1.8778 to 3.4338. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d10, d14, d18
    1: (14.88305, 1.89485, 3.26126, 0.50009),
    2: (6.9758, 6.1955, 2.5341, 0.49998),
    3: (2.28964, 11.88154, 1.6, 0.49965),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-6.7681, 0.0, 1.0812e-06, -1.3937e-08),
    3: (-7.1823, 0.00025037, 4.0271e-07, -1.3487e-08),
    5: (-1.0055, -0.00021413, 0.0, 0.0),
    6: (-43.9099, -0.00012952, 0.0, 0.0),
    10: (0.0, -0.003691, 8.6183e-05, -2.7146e-05),
    11: (0.0, -0.00048312, 1.1957e-05, 0.0),
    13: (0.0, -0.00037266, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d10, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-12.3442, 0.8, 1.497),  # 1
        (13.4553, 0.5314, 1.63494),
        (28.523, d3, None),
        (INF, 0.3, None),
        (9.0189, 1.7947, 1.77377),  # 5
        (-17.3973, 0.0791, None),
        (7.2281, 1.7188, 1.816),
        (-40.0282, 0.4, 1.76182),
        (5.8, 0.1, 1.63494),
        (3.3167, d10, None),  # 10
        (-17.7768, 0.5, 1.497),
        (390.0428, 2.38679, None),
        (75.0584, 1.35, 1.83481),
        (-9.4, d14, None),
        (INF, 0.5, 1.54771),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7403345B2/embodiment-2")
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

"""Zoom lens, 5 elements, 6.12 to 17.81 mm, f/2.94 to 5.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d7, d9
    1: (10.45, 1.13, 7.8),
    2: (4.05, 1.75, 12.22),
    3: (1.36, 2.1, 17.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-80.0145, -0.000562171, 5.99271e-05, -9.36504e-07, -1.43218e-08),
    3: (-0.293576, 0.000995239, -0.00011384, 1.65856e-05, -5.79134e-07),
    4: (-0.645618, -0.00157415, -8.00231e-05, -8.59288e-06, 4.87138e-07),
    7: (-0.532882, 0.00361062, -1.82861e-05, -8.7946e-05, -2.59034e-06),
    8: (0.0, 0.00559331, 0.000201694, 9.70049e-06, -1.53705e-06),
    9: (-13.9092, 0.00246004, 0.000228122, 3.36471e-05, 0.0),
}  # fmt: skip


def rows(d3, d7, d9):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-16.399, 0.6, 1.48749),  # 1
        (4.638, 0.4, 1.62524),
        (6.398, d3, None),
        (4.121, 2.39, 1.58313),
        (-10.859, 0.25, None),  # 5
        (9.835, 0.56, 1.7552),
        (2.985, d7, None),
        (15.879, 1.35, 1.71999),
        (-14.398, d9, None),
        (INF, 1.0, 1.51633),  # 10
        (INF, 0.45, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7679838B2/example-2")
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

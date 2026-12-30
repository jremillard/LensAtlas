"""Zoom lens, 13 elements, 7.21 to 20.38 mm, f/1.8 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.36  # no value depends on it

POSITIONS = {  # d10, d22, d27
    1: (39.11, 1.2, 6.165875),
    2: (22.77, 8.98, 6.166555),
    3: (2.16, 36.73, 6.158994),
}


def rows(d10, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (111.878, 4.5, 1.60311),  # 1
        (504.111, 0.15, None),
        (46.221, 2.5, 1.804),
        (16.601, 8.0, None),
        (-187.614, 3.0, 1.63636),  # 5
        (-37.179, 1.0, None),
        (-67.869, 1.5, 1.83481),
        (20.811, 2.5, None),
        (18.821, 3.28, 1.84666),
        (26.584, d10, None),  # 10
        (45.519, 3.0, 1.80518),
        (-1152.779, 0.8, None),
        (INF, 1.2, None),
        (175.398, 7.0, 1.60311),
        (-48.169, 1.25, None),  # 15
        (-17.331, 2.09, 1.80518),
        (-25.206, 11.99, 1.62606),
        (-29.639, 0.15, None),
        (90.82, 1.41, 1.84666),
        (26.208, 3.75, None),  # 20
        (38.857, 5.0, 1.7725),
        (-38.857, d22, None),
        (29.614, 1.2, 1.80518),
        (16.028, 3.4, 1.51633),
        (-299.43, 16.0, None),  # 25
        (INF, 5.4, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838666A/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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

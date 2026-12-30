"""Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d19
    1: (40.44, 1.1, 37.789251),
    2: (17.75, 8.54, 37.782936),
    3: (2.0, 18.24, 37.774834),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.5414e-06, -3.9349e-09, -1.8128e-12),
}  # fmt: skip


def rows(d7, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (119.151, 2.0, 1.79952),  # 1
        (25.366, 7.14, None),
        (129.09, 1.9, 1.7725),
        (92.893, 0.1, None),
        (38.489, 4.65, 1.80518),  # 5
        (83.341, 0.2, 1.58921),
        (83.341, d7, None),
        (33.808, 3.93, 1.7725),
        (-401.33, 2.7, None),
        (26.422, 3.46, 1.7725),  # 10
        (125.719, 0.87, None),
        (-150.833, 7.0, 1.80518),
        (18.279, 4.11, None),
        (309.005, 2.59, 1.58144),
        (-35.631, d15, None),  # 15
        (-131.276, 1.81, 1.71736),
        (-69.939, 0.5, None),
        (-48.221, 1.5, 1.6968),
        (-81.622, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4844599A/example-8")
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

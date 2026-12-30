"""Zoom lens, 17 elements, 28.82 to 131.94 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d16, d19, d24, d30
    1: (2.5, 18.5, 1.0, 1.0, 9.5, 41.167564),
    2: (19.5, 10.7, 2.96, 3.35, 5.18, 48.975668),
    3: (36.5, 1.9, 3.38, 6.87, 1.25, 57.773491),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (0.0, 3.59281e-06, 7.08994e-09, -2.19861e-11, 2.18379e-14),
}  # fmt: skip


def rows(d5, d13, d16, d19, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (149.235, 2.5, 1.84666),  # 1
        (60.975, 8.6, 1.6968),
        (877.867, 0.2, None),
        (50.49, 6.8, 1.713),
        (135.038, d5, None),  # 5
        (81.95, 1.2, 1.83481),
        (15.777, 6.5, None),
        (-70.847, 1.1, 1.804),
        (38.187, 0.2, None),
        (26.169, 5.3, 1.84666),  # 10
        (-37.598, 0.5, None),
        (-31.906, 1.1, 1.83481),
        (121.151, d13, None),
        (25.727, 1.0, 1.834),
        (15.091, 4.0, 1.65844),  # 15
        (-54.842, d16, None),
        (35.066, 3.4, 1.51742),
        (-22.39, 1.0, 1.84666),
        (-218.578, d19, None),
        (-133.804, 2.2, 1.84666),  # 20
        (-25.6, 1.0, 1.70154),
        (36.651, 1.7, None),
        (-36.411, 1.0, 1.834),
        (-79.18, d24, None),
        (70.535, 7.2, 1.6968),  # 25
        (-27.39, 0.2, None),
        (103.445, 2.7, 1.60311),
        (-491.553, 5.1, None),
        (-23.133, 2.0, 1.84666),
        (-40.203, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6061180A/example-8")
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

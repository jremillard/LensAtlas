"""Zoom lens, 10 elements, 24.5 to 47 mm, f/3.65. Optiland 0.7.1.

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

POSITIONS = {  # d10, d19
    1: (28.258, 40.1641),
    2: (1.0, 59.37163),
}


def rows(d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (56.156, 7.293, 1.517),  # 1
        (320.266, 0.1, None),
        (83.131, 3.444, 1.804),
        (25.469, 5.142, None),
        (75.186, 2.0, 1.804),  # 5
        (28.026, 2.864, None),
        (63.621, 2.5, 1.643),
        (26.621, 4.844, None),
        (30.017, 4.0, 1.805),
        (75.243, d10, None),  # 10
        (55.23, 14.15, 1.603),
        (-18.062, 2.1, 1.805),
        (-38.684, 2.0, None),
        (18.81, 3.5, 1.596),
        (116.243, 1.062, None),  # 15
        (-102.385, 5.319, 1.785),
        (20.23, 2.213, None),
        (-232.898, 2.193, 1.786),
        (-26.201, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4159165A/table-vi")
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
print(json.dumps(out))

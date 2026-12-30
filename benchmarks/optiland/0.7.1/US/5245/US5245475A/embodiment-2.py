"""Endoscope objective, 7 elements, 10 to 19.048 mm, f/4.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d8, d16
    1: (1.615, 2.901, 6.026392),
    2: (4.028, 0.487, 6.029083),
}


def rows(d5, d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 0.4432, 1.51633),  # 1
        (INF, 1.3029, None),
        (5.4621, 0.6869, 1.56384),
        (-5.4621, 0.3545, 1.60342),
        (INF, d5, None),  # 5
        (-2.985, 0.6515, 1.883),
        (-1.7639, 0.3545, 1.63854),
        (4.8242, d8, None),
        (INF, 1.1522, 1.62299),
        (-6.0277, 0.6204, None),  # 10
        (4.1898, 2.1715, 1.51633),
        (-9.2016, 1.1984, None),
        (-4.1943, 0.4432, 1.84666),
        (-18.0779, 1.653, None),
        (INF, 0.4432, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5245475A/embodiment-2")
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

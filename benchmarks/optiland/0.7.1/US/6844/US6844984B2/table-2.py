"""Zoom projection lens for a picture chip, 25.8 to 30 mm, F/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14
    1: (5.89, 18.21),
    2: (2.55, 21.56),
}


def rows(d6, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (60.43, 1.8, 1.67341),  # 1
        (14.75, 4.14, None),
        (18.97, 2.94, 1.69413),
        (41.57, 1.8, None),
        (-76.63, 1.6, 1.52458),  # 5
        (76.63, d6, None),
        (17.15, 3.41, 1.83935),
        (39.81, 2.8, 1.7343),
        (11.97, 1.17, None),
        (24.76, 2.64, 1.77621),  # 10
        (-79.72, 0.2, None),
        (14.23, 4.6, 1.80832),
        (-17.4, 1.2, 1.65222),
        (10.37, d14, None),
        (35.48, 8.1, 1.67341),  # 15
        (-347.16, 6.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844984B2/table-2")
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

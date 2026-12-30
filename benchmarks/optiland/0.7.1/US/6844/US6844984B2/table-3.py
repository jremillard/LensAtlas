"""Zoom projection lens for a picture chip, 19.2 to 22.3 mm, F/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.96  # no value depends on it

POSITIONS = {  # d6, d13
    1: (5.4, 14.0),
    2: (2.96, 16.51),
}


def rows(d6, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (43.8, 3.0, 1.67402),  # 1
        (11.87, 4.93, None),
        (16.3, 2.5, 1.7231),
        (34.64, 1.3, None),
        (-112.67, 2.6, 1.6152),  # 5
        (40.07, d6, None),
        (12.65, 3.74, 1.81264),
        (9.47, 0.95, None),
        (19.32, 2.43, 1.75844),
        (-40.6, 0.1, None),  # 10
        (11.88, 4.23, 1.79012),
        (-9.94, 1.28, 1.67765),
        (8.28, d13, None),
        (29.4, 6.3, 1.6734),
        (-108.14, 4.7, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844984B2/table-3")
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

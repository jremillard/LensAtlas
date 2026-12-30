"""Zoom lens, 10 elements, 82.5 to 55 mm, f/3.02 to 2.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d21
    1: (2.0, 27.781, 9.859462),
    2: (17.471, 11.375, 9.858075),
    3: (30.732, 2.0, 9.857413),
}


def rows(d4, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (676.585, 4.0, 1.618),  # 1
        (45.769, 11.163, None),
        (44.004, 4.0, 1.84666),
        (50.24, d4, None),
        (62.527, 5.0, 1.618),  # 5
        (754.256, 0.5, None),
        (82.261, 3.0, 1.80518),
        (41.588, 2.0, None),
        (54.541, 7.0, 1.618),
        (-137.617, d10, None),  # 10
        (33.19, 8.0, 1.84666),
        (32.84, 14.0, None),
        (-103.203, 4.0, 1.6815),
        (45.848, 10.0, None),
        (5254.861, 4.0, 1.80518),  # 15
        (93.889, 12.0, 1.6968),
        (-63.501, 0.5, None),
        (68.713, 16.0, 1.618),
        (-170.704, 5.0, None),
        (INF, 40.0, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-15")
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

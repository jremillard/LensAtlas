"""Zoom lens, 7 elements, 39.16 to 101.968 mm, f/4.5 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (16.76, 7.42191),
    2: (7.96, 32.611365),
    3: (2.5, 73.307513),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (19.559, 2.06, 1.72336),  # 1
        (33.573, 2.87, None),
        (-15.33, 1.5, 1.883),
        (20.954, 5.0, 1.60978),
        (-14.669, 0.84, None),  # 5
        (31.005, 3.42, 1.48749),
        (-25.927, 0.5, None),
        (INF, d8, None),
        (-43.727, 3.11, 1.83821),
        (-18.463, 1.93, None),  # 10
        (-16.78, 1.5, 1.835),
        (-113.762, 3.58, None),
        (-15.868, 1.5, 1.48749),
        (-39.754, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-9")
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

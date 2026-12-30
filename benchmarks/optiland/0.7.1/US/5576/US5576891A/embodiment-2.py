"""Zoom lens, 7 elements, 39.165 to 102.049 mm, f/4.6 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (16.54, 7.517041),
    2: (7.87, 32.352236),
    3: (2.5, 72.432947),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (20.431, 2.05, 1.8061),  # 1
        (38.579, 2.43, None),
        (-16.314, 1.5, 1.883),
        (21.365, 0.12, None),
        (22.259, 5.0, 1.56883),  # 5
        (-14.896, 0.98, None),
        (35.352, 3.42, 1.48749),
        (-23.437, 0.5, None),
        (INF, d9, None),
        (-59.076, 3.26, 1.834),  # 10
        (-18.91, 1.67, None),
        (-17.007, 1.5, 1.835),
        (-297.004, 3.72, None),
        (-16.04, 1.5, 1.48749),
        (-42.194, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-2")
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

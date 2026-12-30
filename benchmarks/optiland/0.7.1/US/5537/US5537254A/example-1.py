"""Zoom lens, 4 elements, 22.65 to 42.74 mm, f/8 to 12.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8
    1: (7.9, 7.181218),
    2: (4.216, 11.13712),
    3: (1.531, 16.56815),
}


def rows(d2, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-18.7918, 1.2, 1.788),  # 1
        (-244.544, d2, None),
        (INF, 1.0, None),
        (11.7621, 2.291, 1.501),
        (-5.02512, 1.0, 1.75),  # 5
        (-9.21898, 15.969, None),
        (-7.31266, 1.2, 1.713),
        (-19.009, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5537254A/example-1")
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

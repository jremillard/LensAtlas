"""Camera lens, 8 elements, 51.6 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d16
    1: (INF, 4.55, 1.0, 1.0, 40.955832),
    2: (74.828778, 10.6, 12.46, 37.54, 39.832228),
}


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-531.25, 2.23, 1.72),  # 1
        (-61.75, 0.15, None),
        (22.0, 3.04, 1.7859),
        (78.06, 1.05, None),
        (-137.25, 1.19, 1.60342),  # 5
        (19.0, d6, None),
        (INF, 4.05, None),
        (-16.21, 1.62, 1.69895),
        (-85.24, 3.71, 1.7725),
        (-19.66, 0.15, None),  # 10
        (-139.17, 2.52, 1.7725),
        (-40.93, d12, None),
        (346.13, 2.53, 1.48749),
        (-120.56, d14, None),
        (58.13, 1.82, 1.51633),  # 15
        (40.9, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4807983A/example-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))

"""Endoscope objective with two focal lengths, 2.265 and 3.672 mm, field 85 to 45.8 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.11  # no value depends on it

POSITIONS = {  # d4, d8
    1: (3.06, 0.7),
    2: (0.5, 3.26),
}


def rows(d4, d8):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (INF, 0.6, 1.883),  # 1
        (3.447, 0.55, None),
        (INF, 5.15, 1.8061),
        (INF, d4, None),
        (7.259, 1.3, 1.56873),  # 5
        (-7.259, 0.1, None),
        (INF, 0.9, 1.56873),
        (-6.163, d8, None),
        (12.639, 1.8, 1.51633),
        (-2.598, 0.7, 1.84666),  # 10
        (-8.314, 0.15, None),
        (INF, 0.5, 1.51633),
        (INF, 2.76, None),
        (INF, 1.0, 1.51633),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4976522A/embodiment-4")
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
out["image_height_1"] = None  # this program cannot calculate it
out["image_height_2"] = None  # this program cannot calculate it
print(json.dumps(out))

"""Endoscope objective with two focal lengths, 2.265 and 3.748 mm, field 80.6 to 43.5 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.11  # no value depends on it

POSITIONS = {  # d5, d9
    1: (3.154, 0.7),
    2: (0.5, 3.354),
}


def rows(d5, d9):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-6.2823, 0.8, 1.883),  # 1
        (-3.5704, 0.4, 1.53256),
        (2.173, 0.65, None),
        (INF, 5.15, 1.8061),
        (INF, d5, None),  # 5
        (6.0248, 1.3, 1.56873),
        (-8.1683, 0.1, None),
        (INF, 0.9, 1.56873),
        (-6.6042, d9, None),
        (21.7526, 1.8, 1.53256),  # 10
        (-2.3886, 0.7, 1.84666),
        (-8.7018, 0.15, None),
        (INF, 0.5, 1.51633),
        (INF, 3.4526, None),
        (INF, 1.0, 1.51633),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4976522A/embodiment-5")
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
out["image_height_2"] = None  # this program cannot calculate it
print(json.dumps(out))

"""Projector for a small display inside an operating microscope, by Olympus. Optiland 0.7.1.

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
DISTANCE = 36.5711  # of the object

POSITIONS = {  # d7
    1: (6.0,),
    2: (21.5536,),
}


def rows(d7):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (85.0398, 2.1, 1.76182),  # 1
        (29.4024, 4.5, 1.51633),
        (-40.1071, 2.0, None),
        (492.0841, 2.5, 1.51742),
        (-51.2531, 15.0, None),  # 5
        (INF, 12.0, 1.56883),
        (INF, d7, None),
        (INF, 11.0, 1.56883),
        (INF, 2.4, None),
        (14.2721, 4.0, 1.51742),  # 10
        (-8.0096, 1.1, 1.76182),
        (-16.512, 8.5, None),
        (INF, 14.0, 1.56883),
        (INF, 0.5, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6088154A/projecting-system-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
print(json.dumps(out))

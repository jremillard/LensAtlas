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
DISTANCE = 36.5  # of the object

POSITIONS = {  # d6
    1: (36.5,),
    2: (52.05635,),
}


def rows(d6):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (112.1074, 2.8, 1.816),  # 1
        (-112.1074, 3.1, None),
        (-129.102, 2.2, 1.84666),
        (129.102, 3.1, None),
        (72.0703, 3.2, 1.816),  # 5
        (-72.0703, d6, None),
        (39.0847, 2.2, 1.883),
        (-19.1041, 1.2, None),
        (-12.4648, 1.2, 1.72151),
        (12.4648, 1.2, None),  # 10
        (15.7439, 2.7, 1.883),
        (-25.2987, 8.97, None),
        (INF, 14.0, 1.56883),
        (INF, 0.7667, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6088154A/projecting-system-2")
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

"""Zoom eyepiece, 8 elements, 60.6 to 25.7 mm, f/3.8 to 1.6. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d15
    1: (22.76, 2.0, 35.929259),
    2: (4.72, 20.04, 33.546572),
}


def rows(d2, d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (35.662, 3.7, 1.60311),  # 1
        (379.4, d2, None),
        (-238.662, 1.5, 1.804),
        (35.885, 3.72, None),
        (-23.956, 1.5, 1.49176),  # 5
        (INF, d6, None),
        (132.519, 3.5, 1.49176),
        (-92.684, 0.2, None),
        (96.933, 7.0, 1.6516),
        (-80.683, 0.2, None),  # 10
        (524.14, 3.5, 1.80518),
        (46.07, 11.0, 1.6516),
        (-53.018, 0.2, None),
        (102.35, 6.0, 1.48749),
        (-87.1, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124985A/embodiment-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))

"""Telephoto lens, 7 elements, 95.721 to 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d10, d12
    1: (INF, 15.43, 19.99, 33.53403),
    2: (1033.4, 21.5, 13.92, 33.53377),
}


def rows(d7, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (82.93, 5.07, 1.6031),  # 1
        (-717.67, 0.15, None),
        (38.53, 8.28, 1.6031),
        (68.32, 0.25, None),
        (21.05, 4.51, 1.67),  # 5
        (54.18, 2.08, 1.7174),
        (16.51, d7, None),
        (318.73, 2.33, 1.8052),
        (-55.68, 1.03, 1.7883),
        (31.58, d10, None),  # 10
        (47.4, 3.76, 1.5173),
        (-92.13, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4610514A/embodiment-5")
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
out["m_near"] = magnification(lens)
print(json.dumps(out))

"""Telephoto lens, 7 elements, 94.435 to 100 mm, f/2.8. Optiland 0.7.1.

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
    1: (INF, 15.57, 20.37, 35.11921),
    2: (1033.3, 21.67, 14.27, 35.11955),
}


def rows(d7, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (79.47, 3.82, 1.6177),  # 1
        (2288.53, 0.15, None),
        (38.76, 7.49, 1.6177),
        (75.59, 0.25, None),
        (21.2, 4.23, 1.67),  # 5
        (53.87, 1.5, 1.7006),
        (16.95, d7, None),
        (1371.19, 2.33, 1.8052),
        (-55.06, 1.03, 1.67),
        (30.01, d10, None),  # 10
        (45.07, 3.01, 1.4952),
        (-195.3, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4610514A/embodiment-2")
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

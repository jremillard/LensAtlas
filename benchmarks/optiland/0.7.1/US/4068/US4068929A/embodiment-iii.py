"""Telephoto lens, 7 elements, 293.1 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d9, d12
    1: (INF, 86.52, 3.87, 110.762907),
    2: (5720.04, 77.23, 13.16, 110.772069),
}


def rows(d6, d9, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (128.43, 21.42, 1.43387),  # 1
        (-174.505, 14.5, None),
        (-144.731, 4.03, 1.7859),
        (-1246.09, 10.18, None),
        (220.65, 16.18, 1.48749),  # 5
        (-735.114, d6, None),
        (73.523, 6.0, 1.7),
        (468.658, 1.0, 1.7552),
        (122.354, d9, None),
        (82.086, 4.5, 1.72151),  # 10
        (385.82, 1.0, 1.6935),
        (43.986, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4068929A/embodiment-iii")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
print(json.dumps(out))

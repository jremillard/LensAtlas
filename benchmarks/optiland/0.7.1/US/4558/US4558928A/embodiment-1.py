"""Telephoto lens, 10 elements, 100 to 100.54 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d13, d18
    1: (9.8, 4.58, 22.0, 32.06672),
    2: (12.01, 4.82, 19.55, 32.05707),
    3: (16.61, 5.65, 14.13, 32.06814),
}


def rows(d8, d10, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (49.723, 10.27, 1.497),  # 1
        (-295.473, 0.2, None),
        (46.505, 6.66, 1.617),
        (171.355, 3.0, None),
        (-576.598, 2.73, 1.65412),  # 5
        (30.885, 2.78, None),
        (39.886, 6.09, 1.497),
        (336.723, d8, None),
        (-163.418, 3.1, 1.50378),
        (99.461, d10, None),  # 10
        (320.766, 3.89, 1.68893),
        (-49.512, 1.67, 1.52682),
        (30.977, d13, None),
        (71.958, 3.67, 1.788),
        (-42.169, 1.4, None),  # 15
        (-39.083, 1.38, 1.60342),
        (26.172, 4.13, 1.6779),
        (-833.973, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4558928A/embodiment-1")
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
print(json.dumps(out))

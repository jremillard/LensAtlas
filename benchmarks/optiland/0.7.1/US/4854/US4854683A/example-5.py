"""Zoom lens, 6 elements, 39.1 to 67.9 mm, f/3.6 to 6.3. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10, d12
    1: (11.241, 1.69, 8.959794),
    2: (5.424, 17.77, 8.932546),
    3: (1.008, 38.949, 8.881926),
}


def rows(d6, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (11.496, 2.55, 1.834),  # 1
        (44.317, 0.56, None),
        (-117.741, 0.8, 1.6727),
        (9.76, 4.99, None),
        (24.192, 3.0, 1.497),  # 5
        (-19.455, d6, None),
        (-28.671, 3.1, 1.717),
        (-15.013, 2.28, None),
        (-12.739, 1.3, 1.6968),
        (-1198.448, d10, None),  # 10
        (323.914, 5.4, 1.62041),
        (-57.525, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854683A/example-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

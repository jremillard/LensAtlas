"""Zoom projection lens, 8 elements, 117 to 187.2 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d17
    1: (3720.2, 47.01, 190.9322),
    2: (3719.5, 19.31, 225.9395),
    3: (3718.7, 2.0, 261.6741),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (97.11306, 3.8, 1.834),  # 1
        (47.39013, 19.01, None),
        (-169.12732, 3.8, 1.712999),
        (144.41371, 0.3, None),
        (84.27286, 8.0, 1.728251),  # 5
        (-872.36087, d6, None),
        (182.6112, 6.0, 1.712999),
        (-390.99953, 0.3, None),
        (82.28925, 5.0, 1.516798),
        (248.85672, 20.64, None),  # 10
        (INF, 5.01, None),
        (-67.62239, 3.8, 1.717359),
        (133.51426, 6.93, None),
        (-138.40205, 7.1, 1.712999),
        (-76.74436, 0.3, None),  # 15
        (388.3588, 8.0, 1.563839),
        (-67.77176, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5644435A/embodiment-3")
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
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

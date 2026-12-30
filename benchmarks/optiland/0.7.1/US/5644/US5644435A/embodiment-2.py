"""Zoom projection lens, 8 elements, 117 to 175.5 mm, f/4.5. Optiland 0.7.1.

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
    1: (3721.1, 43.04, 190.1465),
    2: (3720.7, 18.29, 219.1015),
    3: (3720.4, 1.8, 248.5435),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (102.44523, 3.8, 1.834),  # 1
        (48.76589, 15.5, None),
        (-386.84997, 3.8, 1.712999),
        (111.07785, 3.59, None),
        (79.1798, 8.0, 1.728251),  # 5
        (914.40918, d6, None),
        (INF, 6.0, 1.712999),
        (-150.26591, 0.3, None),
        (82.5005, 5.0, 1.516798),
        (320.65297, 24.27, None),  # 10
        (INF, 5.49, None),
        (-55.15337, 5.5, 1.717359),
        (259.9815, 7.41, None),
        (-146.49466, 5.0, 1.712999),
        (-63.88569, 0.3, None),  # 15
        (-977.80369, 8.0, 1.563839),
        (-65.8604, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5644435A/embodiment-2")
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

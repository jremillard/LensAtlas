"""Endoscope objective, 6 elements, 1 to 1.096 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d12
    1: (8.004, 1.756, 0.1945, 0.0),
    2: (0.8, 1.1615, 0.8315, 0.0),
}


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 0.3232, 1.883),  # 1
        (1.0879, d2, None),
        (1.8643, 0.3887, 1.762),
        (-3.6291, 0.439, None),
        (INF, 0.381, None),  # 5
        (2.4647, 0.2014, 1.84666),
        (0.9172, 0.6585, 1.51633),
        (-0.8866, d8, None),
        (-0.8937, 0.2593, 1.51633),
        (-498.8448, 0.4802, None),  # 10
        (3.2015, 1.1, 1.757),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433937B1/embodiment-3")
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
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))

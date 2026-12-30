"""Telephoto lens, 7 elements, 251.4 to 278.6 mm, f/3.5. Optiland 0.7.1.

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
    1: (INF, 52.56, 1.22, 104.9728),
    2: (4730.27, 54.06, 6.09, 98.6093),
}


def rows(d6, d9, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (173.019, 14.05, 1.618),  # 1
        (-202.393, 23.17, None),
        (-114.403, 5.2, 1.73),
        (3480.006, 51.78, None),
        (183.248, 7.78, 1.618),  # 5
        (-231.576, d6, None),
        (65.632, 4.0, 1.7),
        (595.39, 1.0, 1.65),
        (84.857, d9, None),
        (100.459, 3.0, 1.735),  # 10
        (-176.924, 1.0, 1.6935),
        (39.579, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4063801A/table-1")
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
out["image"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_near"] = focus(lens)
print(json.dumps(out))

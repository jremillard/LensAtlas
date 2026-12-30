"""Telephoto lens, 6 elements, 250.8 to 276.06 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d8, d11
    1: (INF, 59.72, 1.17, 108.6016),
    2: (4730.88, 61.72, 7.3, 100.4684),
}


def rows(d6, d8, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (184.499, 11.16, 1.618),  # 1
        (-201.838, 23.15, None),
        (-114.3, 5.2, 1.73),
        (3543.068, 46.49, None),
        (182.695, 7.88, 1.618),  # 5
        (-229.238, d6, None),
        (69.773, 1.72, 1.72342),
        (86.229, d8, None),
        (84.282, 3.0, 1.735),
        (-319.319, 1.0, 1.6935),  # 10
        (41.236, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4063801A/table-3")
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

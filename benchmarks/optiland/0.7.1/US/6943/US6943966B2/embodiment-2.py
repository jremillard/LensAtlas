"""Endoscope objective with close focus by a moving lens group, f = 1.547 mm, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.063  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d13
    1: (12.0, 0.8472, 0.1553, 0.0001754038),
    2: (1.45, 0.653, 0.3495, -0.006092609),
}


def rows(d5, d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 0.4466, 1.883),  # 1
        (0.9795, 0.728, None),
        (3.8831, 2.058, 1.7725),
        (-2.2328, 0.0971, None),
        (INF, d5, None),  # 5
        (INF, 0.6019, 1.883),
        (-1.6, d7, None),
        (-2.6, 1.262, 1.6968),
        (-1.4018, 0.2718, 1.84666),
        (10.0, 1.1903, None),  # 10
        (INF, 1.0, 1.52287),
        (INF, 0.0, None),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943966B2/embodiment-2")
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
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))

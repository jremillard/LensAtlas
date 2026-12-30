"""Endoscope objective with close focus by a moving lens group, f = 1.75 mm, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.088  # no value depends on it

POSITIONS = {  # object distance, d5, d8, d10, d11
    1: (12.0, 1.0, 1.9128, 0.0, -2.9774e-05),
    2: (3.5, 0.8, 2.1128, 0.2708, -3.50127e-05),
}


def rows(d5, d8, d10, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 0.46, 1.883),  # 1
        (2.0, 0.75, None),
        (5.908, 2.12, 1.7725),
        (-5.0, 0.1, None),
        (INF, d5, None),  # 5
        (4.0, 1.3, 1.6968),
        (-2.0, 0.28, 1.84666),
        (-3.0, d8, None),
        (INF, 1.25, 1.52287),
        (INF, d10, None),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943966B2/embodiment-4")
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

"""Lens for microfilm size pictures, focal length adjustable by 2 percent, 38.9 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d9, d11
    1: (975.26, 1.0922, 1.0922, 22.3743),
    2: (954.21, 0.6477, 0.6477, 22.7932),
    3: (937.15, 0.2032, 0.2032, 23.1956),
}


def rows(d2, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (19.685, 2.7178, 1.734),  # 1
        (48.5648, d2, None),
        (9.4488, 2.9718, 1.651),
        (16.9418, 0.889, 1.722),
        (7.239, 4.9276, None),  # 5
        (INF, 6.4516, None),
        (-8.8646, 0.889, 1.62),
        (-31.115, 2.6924, 1.651),
        (-13.1572, d9, None),
        (-148.082, 3.0734, 1.734),  # 10
        (-20.3454, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4057329A/example-1")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

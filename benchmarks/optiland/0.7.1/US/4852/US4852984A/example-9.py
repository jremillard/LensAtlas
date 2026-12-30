"""Telephoto lens, 10 elements, 200 mm, f/1.86. Optiland 0.7.1.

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

POSITIONS = {  # d10, d13, d18
    1: (21.0, 32.2, 72.089219),
    2: (35.49, 17.71, 72.085717),
}


def rows(d10, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (123.12, 19.0, 1.497),  # 1
        (-430.59, 0.72, None),
        (89.981, 13.2, 1.497),
        (255.652, 6.0, None),
        (-704.106, 4.7, 1.65412),  # 5
        (110.405, 18.0, None),
        (67.274, 15.55, 1.497),
        (502.839, 0.5, None),
        (44.766, 4.5, 1.6968),
        (34.941, d10, None),  # 10
        (-1069.676, 6.0, 1.84666),
        (-106.363, 2.5, 1.6134),
        (57.199, d13, None),
        (-35.135, 4.4, 1.65412),
        (-475.931, 8.49, 1.6516),  # 15
        (-42.493, 0.15, None),
        (96.893, 5.5, 1.618),
        (-241.315, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4852984A/example-9")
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

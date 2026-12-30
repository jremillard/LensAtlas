"""Zoom lens, 5 elements, 40 to 60 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10
    1: (21.2, 2.723573),
    2: (15.2, 16.077625),
    3: (11.2, 29.440642),
}


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (20.56, 3.22, 1.755),  # 1
        (-334.58, 0.86, None),
        (-28.34, 5.0, 1.7495),
        (22.66, 3.21, None),
        (39.21, 2.1, 1.6968),  # 5
        (-20.37, d6, None),
        (-15.53, 1.0, 1.7725),
        (-424.7, 0.43, None),
        (-140.28, 6.78, 1.64328),
        (-29.44, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4659186A/example-4")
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

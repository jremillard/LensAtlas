"""Endoscope objective, 9 elements, 1.075 to 1.318 mm, f/3.454 to 3.752. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 10
EPD = 0.054  # no value depends on it

POSITIONS = {  # d7, d9, d10, d12
    1: (0.772, 0.1884, 0.4165, 0.6307),
    2: (0.0706, 0.8898, 0.7444, 0.3028),
}


def rows(d7, d9, d10, d12):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.383, 1.88815),  # 1
        (1.3137, 1.054, None),
        (153.3896, 0.797, 1.51825),
        (-3.5841, 0.38, None),
        (-2.2715, 0.542, 1.72733),  # 5
        (7.377, 0.752, 1.77621),
        (-2.6647, d7, None),
        (2.832, 0.718, 1.59667),
        (-19.9623, d9, None),
        (INF, d10, None),  # 10
        (-6.107, 0.903, 1.70442),
        (4.5555, d12, None),
        (3.8753, 0.766, 1.77621),
        (-46.7115, 0.032, None),
        (2.6535, 1.325, 1.69979),  # 15
        (-2.8117, 0.478, 1.97189),
        (-38.5243, 0.162, None),
        (INF, 0.32, 1.51825),
        (INF, 0.5, None),
        (INF, 0.48, 1.51825),  # 20
        (INF, 0.4, 1.51825),
        (INF, 0.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10996455B2/example-4")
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
print(json.dumps(out))

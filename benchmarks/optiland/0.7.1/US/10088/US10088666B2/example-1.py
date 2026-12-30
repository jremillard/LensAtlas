"""Endoscope zoom objective, 8 elements, 1.04 to 1.47 mm, f/5.7 to 7.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.052  # no value depends on it

POSITIONS = {  # d6, d12
    1: (1.38, 0.143),
    2: (0.028, 1.495),
}


def rows(d6, d12):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.376, 1.883),  # 1
        (1.359, 0.397, None),
        (-44.859, 0.381, 1.62041),
        (-5.196, 0.188, None),
        (-1.552, 0.984, 1.84666),  # 5
        (-1.863, d6, None),
        (INF, 0.124, None),
        (1.905, 0.839, 1.83481),
        (2.912, 0.202, None),
        (10.082, 0.282, 1.84666),  # 10
        (1.54, 0.547, 1.6968),
        (-2.638, d12, None),
        (2.128, 0.282, 1.92286),
        (1.339, 0.34, None),
        (1.962, 0.566, 1.7725),  # 15
        (13.264, 0.62, None),
        (INF, 0.939, 1.51407),
        (INF, 0.282, 1.51),
        (INF, 0.049, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10088666B2/example-1")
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

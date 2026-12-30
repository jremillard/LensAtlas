"""Zoom lens, 10 elements, 100 to 195 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d10, d20
    1: (105.58, 150.349715),
    2: (44.64, 186.980613),
    3: (3.951, 234.564774),
}


def rows(d10, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (598.981, 16.421, 1.60311),  # 1
        (4138.586, 0.403, None),
        (271.278, 9.274, 1.6968),
        (83.54, 34.3, None),
        (1499.682, 14.538, 1.55963),  # 5
        (-349.565, 3.891, None),
        (-425.787, 7.258, 1.7725),
        (128.512, 16.781, None),
        (129.962, 13.784, 1.7552),
        (371.853, d10, None),  # 10
        (191.133, 12.517, 1.6968),
        (-494.492, 8.064, None),
        (90.5, 31.428, 1.65844),
        (1206.049, 7.197, None),
        (-224.771, 12.097, 1.80518),  # 15
        (82.093, 13.124, None),
        (-6882.406, 10.081, 1.53172),
        (-162.768, 0.605, None),
        (2151.097, 12.097, 1.53172),
        (-118.965, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4329022A/example-6")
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

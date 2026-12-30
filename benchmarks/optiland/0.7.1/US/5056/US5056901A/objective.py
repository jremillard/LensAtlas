"""Mapping camera lens, 11 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.2149, 0.0722, 1.51985),  # 1
    (0.477, 0.2196, None),
    (0.642, 0.2297, 1.70065),
    (1.9039, 0.0984, 1.52294),
    (0.7094, 0.0345, None),  # 5
    (0.6349, 0.1967, 1.69649),
    (-0.6241, 0.0394, 1.55156),
    (0.7164, 0.0623, 1.69649),
    (1.6418, 0.0842, None),
    (-6.4468, 0.128, 1.43495),  # 10
    (-0.2319, 0.0017, None),
    (-0.2333, 0.1588, 1.7343),
    (-0.4537, 0.0013, None),
    (1.4434, 0.1645, 1.72794),
    (-3.0995, 0.0722, 1.57126),  # 15
    (1.3011, 0.333, None),
    (-0.4671, 0.0722, 1.51859),
    (-1.2586, 0.269164, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5056901A/objective")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

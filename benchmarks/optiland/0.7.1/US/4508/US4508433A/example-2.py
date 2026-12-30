"""Macro telephoto lens, 8 elements, 92.71 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 266.29896  # of the object

POSITIONS = {  # d6, d11, d14
    1: (23.4562, 8.0482, 84.36332),
}


def rows(d6, d11, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (75.061, 4.0, 1.618),  # 1
        (-59.869, 2.054, None),
        (-50.082, 1.4, 1.76182),
        (-285.675, 0.25, None),
        (68.51, 3.0, 1.618),  # 5
        (-185.718, d6, None),
        (-52.534, 1.25, 1.49388),
        (51.928, 1.868, None),
        (-69.542, 2.25, 1.80518),
        (-23.953, 1.25, 1.60311),  # 10
        (60.351, d11, None),
        (184.454, 1.25, 1.80518),
        (31.489, 5.0, 1.7725),
        (-49.163, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4508433A/example-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
print(json.dumps(out))

"""Zoom lens, 11 elements, 82.8 to 192.98 mm. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d11, d17, d20
    1: (1.59, 22.35, 0.45, 18.93, 39.979938),
    2: (27.45, 11.48, 11.32, 10.37, 48.52136),
    3: (42.0, 4.73, 18.07, 1.28, 57.599709),
}


def rows(d4, d8, d11, d17, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (52.29, 1.8, 1.80518),  # 1
        (37.34, 0.45, None),
        (39.64, 5.0, 1.6516),
        (-4800.15, d4, None),
        (-54.84, 1.2, 1.801),  # 5
        (23.5, 1.0, None),
        (25.39, 3.0, 1.84666),
        (539.21, d8, None),
        (-125.69, 1.2, 1.84666),
        (81.08, 4.5, 1.51118),  # 10
        (-27.8, d11, None),
        (35.2, 3.2, 1.54814),
        (-85.53, 1.4, None),
        (-30.47, 1.2, 1.84666),
        (-51.49, 0.15, None),  # 15
        (-85.72, 2.5, 1.51118),
        (-35.59, d17, None),
        (-95.81, 2.5, 1.80518),
        (-26.29, 1.2, 1.7725),
        (37.15, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5042927A/example-4")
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

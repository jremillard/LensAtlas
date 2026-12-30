"""Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d14, d28
    1: (0.55, 7.4, 10.42, 44.30388),
    2: (10.49, 1.402, 7.0, 53.60302),
    3: (16.62, 0.274, 0.4, 61.21362),
}


def rows(d5, d13, d14, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (148.501, 2.5, 1.80518),  # 1
        (58.233, 9.0, 1.51633),
        (-106.93, 0.1, None),
        (31.261, 5.2, 1.72916),
        (56.152, d5, None),  # 5
        (53.077, 1.5, 1.7725),
        (15.712, 3.2, None),
        (139.937, 3.4, 1.60342),
        (-29.521, 1.0, 1.804),
        (207.838, 2.8, None),  # 10
        (-18.409, 1.0, 1.66687),
        (28.284, 3.2, 1.834),
        (-54.062, d13, None),
        (INF, d14, None),
        (31.123, 5.14, 1.48749),  # 15
        (-76.631, 2.02, None),
        (1490.2, 3.3, 1.48749),
        (-60.161, 0.1, None),
        (109.458, 3.0, 1.617),
        (-140.632, 4.25, None),  # 20
        (-22.961, 2.0, 1.84666),
        (-35.748, 0.2, None),
        (67.841, 8.15, 1.80518),
        (30.118, 3.47, None),
        (-1582.82, 4.0, 1.61941),  # 25
        (-43.736, 0.11, None),
        (45.619, 5.08, 1.56101),
        (108.887, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4506958A/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["f_g1"] = None  # this program cannot calculate it
out["f_g2"] = None  # this program cannot calculate it
out["f_g3"] = None  # this program cannot calculate it
print(json.dumps(out))

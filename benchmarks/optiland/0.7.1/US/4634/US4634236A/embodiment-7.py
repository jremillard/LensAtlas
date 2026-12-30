"""Zoom lens for a 35 mm camera, 11 elements, 35.88 to 102.78 mm, f/3.6 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d17, d20
    1: (0.75, 32.712, 4.55, 43.0156),
    2: (7.942, 20.519, 15.267, 43.0147),
    3: (27.815, 0.309, 40.241, 43.0133),
}


def rows(d3, d9, d17, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (79.818, 1.5, 1.76182),  # 1
        (43.478, 5.558, 1.7725),
        (584.982, d3, None),
        (137.535, 1.2, 1.805),
        (18.718, 6.7, None),  # 5
        (-58.401, 1.4, 1.618),
        (169.678, 0.1, None),
        (34.205, 3.8, 1.76182),
        (515.722, d9, None),
        (33.965, 3.738, 1.757),  # 10
        (301.263, 4.361, None),
        (23.931, 3.738, 1.6405),
        (64.373, 1.869, None),
        (-130.822, 3.738, 1.80518),
        (21.818, 2.492, None),  # 15
        (105.599, 3.115, 1.64769),
        (-36.988, d17, None),
        (43.716, 3.0, 1.62135),
        (328.623, 2.0, 1.62588),
        (64.863, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634236A/embodiment-7")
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

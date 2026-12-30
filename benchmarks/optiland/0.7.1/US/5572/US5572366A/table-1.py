"""Reproduction lens, 7 elements, 263.98 to 233.47 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d12, d14
    1: (2.0, 3.08, 497.0957),
    2: (13.9, 17.36, 656.9042),
    3: (18.85, 12.44, 316.3939),
}


def rows(d2, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-107.46, 2.8, 1.51825),  # 1
        (-272.5, d2, None),
        (81.262, 10.15, 1.66152),
        (-161.88, 8.15, None),
        (-130.0, 3.42, 1.63004),  # 5
        (64.35, 4.01, None),
        (113.0, 7.6, 1.72794),
        (-113.0, 4.01, None),
        (-64.35, 3.42, 1.63004),
        (130.0, 8.15, None),  # 10
        (161.88, 10.15, 1.66152),
        (-81.262, d12, None),
        (272.5, 2.8, 1.51825),
        (107.46, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5572366A/table-1")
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

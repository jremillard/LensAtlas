"""Zoom lens, 8 elements, 100 to 173.85 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (96.39, 96.6404),
    2: (31.01, 116.169858),
    3: (0.93, 131.790279),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (88.61, 5.13, 1.6727),  # 1
        (58.405, 30.83, None),
        (-308.528, 4.36, 1.51633),
        (217.548, 0.51, None),
        (89.303, 8.51, 1.80518),  # 5
        (136.32, d6, None),
        (133.497, 6.82, 1.6968),
        (-752.32, 0.26, None),
        (57.521, 8.32, 1.60311),
        (189.339, 3.08, None),  # 10
        (70.772, 10.65, 1.60311),
        (98.344, 3.15, None),
        (874.583, 7.76, 1.80518),
        (42.628, 13.86, None),
        (203.964, 6.91, 1.63636),  # 15
        (-138.779, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4370031A/example-3")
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

"""Zoom lens, 11 elements, 82.8 to 193.09 mm. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d12, d16, d20
    1: (3.56, 21.02, 0.54, 20.44, 40.093377),
    2: (37.5, 9.55, 14.02, 10.7, 41.424761),
    3: (51.31, 3.07, 12.47, 0.8, 60.061494),
}


def rows(d4, d7, d12, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (54.48, 1.8, 1.80518),  # 1
        (39.05, 0.46, None),
        (41.07, 5.0, 1.60311),
        (-2567.77, d4, None),
        (-43.61, 1.0, 1.7859),  # 5
        (35.57, 2.5, 1.80518),
        (-3509.73, d7, None),
        (286.71, 1.2, 1.84666),
        (46.34, 2.5, 1.60311),
        (574.49, 0.7, None),  # 10
        (-145.33, 3.0, 1.55333),
        (-30.25, d12, None),
        (32.53, 3.6, 1.52325),
        (-89.84, 0.67, None),
        (-49.02, 1.2, 1.80518),  # 15
        (-81.73, d16, None),
        (-204.86, 2.8, 1.84666),
        (-30.48, 1.0, None),
        (-28.03, 1.0, 1.8061),
        (40.26, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5042927A/example-3")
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

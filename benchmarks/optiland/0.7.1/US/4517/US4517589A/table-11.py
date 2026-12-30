"""Reproduction lens, 7 elements, 100 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (68.26, 9.78, 1.6968),  # 1
    (247.44, 0.23, None),
    (43.206, 13.07, 1.713),
    (294.37, 7.47, 1.62588),
    (25.479, 28.48, None),  # 5
    (-29.164, 6.55, 1.68893),
    (1142.1, 12.67, 1.734),
    (-47.123, 0.85, None),
    (714.398, 7.53, 1.6935),
    (-91.252, 0.22, None),  # 10
    (-2666.7, 5.68, 1.6935),
    (-148.7, 26.35, None),
    (INF, 38.67, 1.51633),
    (INF, 7.00049, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4517589A/table-11")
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

"""Projection television lens with gap for a mirror, 24 mm F/4.5, embodiment 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (135.58642, 12.0, 1.6998),  # 1
    (874.87953, 0.09, None),
    (126.33461, 2.84, 1.61686),
    (30.51499, 10.38, None),
    (98.05461, 2.84, 1.64129),  # 5
    (30.15873, 45.13, None),
    (723.13709, 27.18, 1.81264),
    (-63.30892, 0.0, None),
    (INF, 41.97, None),
    (-109.36421, 3.03, 1.81264),  # 10
    (40.89621, 18.0, 1.73234),
    (-66.03057, 0.1, None),
    (569.43909, 6.07, 1.6998),
    (-131.03458, 0.1, None),
    (124.74636, 7.64, 1.6998),  # 15
    (INF, 5.0, None),
    (INF, 51.0, 1.51872),
    (INF, 10.91915, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-8")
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

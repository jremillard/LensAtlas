"""Converter lens, 7 elements, -100 mm. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (42.369, 1.557, 1.7725),  # 1
    (20.641, 1.765, None),
    (33.613, 6.488, 1.5927),
    (-37.957, 1.817, None),
    (-33.94, 2.595, 1.7725),  # 5
    (26.1, 8.954, 1.5407),
    (-34.219, 1.298, None),
    (-38.141, 1.557, 1.744),
    (198.025, 6.669, None),
    (448.88, 11.938, 1.4875),  # 10
    (-24.693, 0.195, None),
    (-173.043, 1.946, 1.805),
    (130.653, -146.142645, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4239340A/embodiment-4")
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

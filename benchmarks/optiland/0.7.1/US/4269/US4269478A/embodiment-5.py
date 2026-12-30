"""Laser scanning lens, 5 elements, 1 mm, f/23.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.6328  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (-0.1932, 0.0171, 1.63612),  # 1
    (-0.1525, 0.0191, None),
    (-0.1472, 0.0163, 1.56459),
    (-4.0709, 0.0133, None),
    (-2.2468, 0.0298, 1.61985),  # 5
    (-0.5051, 0.0008, None),
    (-0.7321, 0.042, 1.61985),
    (-0.3286, 0.0008, None),
    (-1.4918, 0.0393, 1.61985),
    (-0.4171, 1.2166, None),  # 10
    (INF, 0.0135, 1.51462),
    (INF, -0.001631, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4269478A/embodiment-5")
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

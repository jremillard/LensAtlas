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
    (-0.1993, 0.0171, 1.63612),  # 1
    (-0.1565, 0.0191, None),
    (-0.1488, 0.0163, 1.56459),
    (INF, 0.0138, None),
    (-3.3866, 0.0298, 1.61985),  # 5
    (-0.5834, 0.0008, None),
    (-1.015, 0.042, 1.61985),
    (-0.3194, 0.0008, None),
    (-1.1748, 0.0393, 1.61985),
    (-0.4171, 1.2166, None),  # 10
    (INF, 0.0135, 1.51462),
    (INF, -0.001215, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4269478A/embodiment-3")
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

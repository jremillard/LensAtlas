"""Optical disc lens, 4 elements, 7.3762 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.6328  # um
STOP = 1  # not given in the patent
EPD = 0.37  # no value depends on it

ROWS = [  # radius, thickness, index
    (20.35302, 2.2606, 1.7786),  # 1
    (-43.30446, 0.41402, None),
    (-11.56208, 1.016, 1.7786),
    (-22.7838, 8.58774, None),
    (13.50772, 2.16408, 1.7786),  # 5
    (-36.25342, 0.127, None),
    (4.73456, 2.18694, 1.7786),
    (6.57606, 3.353449, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3942877A/embodiment-1")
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

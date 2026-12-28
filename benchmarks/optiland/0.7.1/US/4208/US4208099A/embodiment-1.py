"""US4208099A/embodiment-1: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius, thickness, index
    (-1.217, 0.4765, 1.6134),  # 1
    (-3.3781, 1.0746, 1.783),
    (-2.0982, 3.999, None),
    (3.7586, 0.6402, 1.497),
    (-2.3155, 0.2462, 1.7847),  # 5
    (-75.5106, 0.0345, None),
    (2.6282, 0.9229, 1.497),
    (-1.8391, 0.2997, 1.5213),
    (8.6105, 0.0246, None),
    (1.7302, 0.7229, 1.497),  # 10
    (15.5604, 0.0246, None),
    (1.0336, 1.0847, 1.78472),
    (0.6362, 0.1657, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4208099A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["fg1"] = value(build(ROWS[3:13]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))

"""US4280757A/embodiment-2: microscope objective, 8 elements, 1 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.3

ROWS = [  # radius, thickness, index
    (-10.1701, 0.2069, 1.50847),  # 1
    (0.9294, 0.6232, 1.43389),
    (-1.0474, 0.2094, 1.6425),
    (-2.3414, 2.0566, None),
    (2.1188, 0.6232, 1.43389),  # 5
    (-2.5315, 0.1745, 1.64769),
    (-3.3946, 0.0262, None),
    (1.3783, 0.4612, 1.497),
    (10.7611, 0.0125, None),
    (0.7913, 0.6484, 1.43389),  # 10
    (-1.7248, 0.3116, 1.64769),
    (0.92, 0.13183, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4280757A/embodiment-2")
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
print(json.dumps(out))

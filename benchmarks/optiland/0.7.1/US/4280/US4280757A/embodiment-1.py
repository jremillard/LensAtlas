"""US4280757A/embodiment-1: microscope objective, 8 elements, 1 mm, NA 0.65. Optiland 0.7.1.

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
    (11.4926, 0.2051, 1.6425),  # 1
    (1.0258, 0.6177, 1.43389),
    (-1.1828, 0.2076, 1.50847),
    (-2.9945, 2.0385, None),
    (2.148, 0.6177, 1.43389),  # 5
    (-1.4447, 0.173, 1.56883),
    (-3.8496, 0.0259, None),
    (1.4916, 0.4571, 1.497),
    (-5.4807, 0.0124, None),
    (0.8122, 0.6425, 1.43389),  # 10
    (-1.226, 0.3089, 1.61659),
    (0.9781, 0.13041, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4280757A/embodiment-1")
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
out["fg1"] = value(build(ROWS[4:12]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:4]).paraxial.f2())
print(json.dumps(out))

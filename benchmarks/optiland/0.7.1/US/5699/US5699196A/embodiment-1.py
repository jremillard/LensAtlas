"""US5699196A/embodiment-1: microscope objective, 9 elements, 1 mm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.5

ROWS = [  # radius, thickness, index
    (-1.7674, 0.36, 1.48749),  # 1
    (2.1879, 0.9513, 1.53172),
    (-3.2047, 6.0004, None),
    (5.4989, 0.3, 1.60342),
    (2.5108, 1.1201, 1.43425),  # 5
    (-2.248, 0.3, 1.68893),
    (-7.8889, 0.046, None),
    (5.8612, 0.7226, 1.49782),
    (-5.9502, 0.315, None),
    (1.3435, 1.0953, 1.43425),  # 10
    (-3.3217, 0.2, 1.51823),
    (3.0257, 0.036, None),
    (0.672, 0.6664, 1.77072),
    (0.4501, 0.218, None),
    (INF, 0.17, 1.52216),  # 15
    (INF, -0.08932, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5699196A/embodiment-1")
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

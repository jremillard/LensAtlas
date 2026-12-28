"""US4279476A/embodiment-1: microscope objective, 6 elements, 1 mm, NA 0.65. Optiland 0.7.1.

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
    (17.947, 0.434, 1.48749),  # 1
    (-1.473, 0.166, 1.641),
    (-4.537, 4.704, None),
    (1.148, 0.423, 1.43389),
    (-0.977, 0.112, 1.7552),  # 5
    (-59.973, 0.011, None),
    (1.045, 0.292, 1.713),
    (-7.868, 0.011, None),
    (0.577, 0.567, 1.762),
    (0.317, 0.09284, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4279476A/embodiment-1")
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

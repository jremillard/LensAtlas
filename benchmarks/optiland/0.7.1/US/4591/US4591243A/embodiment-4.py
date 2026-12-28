"""US4591243A/embodiment-4: microscope objective, 11 elements, 1 mm, NA 0.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1

ROWS = [  # radius, thickness, index
    (-1.1646, 0.699, 1.726),  # 1
    (1.8322, 0.725, 1.78472),
    (-1.8343, 0.026, None),
    (-18.8426, 0.341, 1.497),
    (-1.891, 0.183, 1.71636),  # 5
    (3.4543, 1.13, None),
    (-7.302, 0.469, 1.74),
    (4.4735, 1.198, 1.497),
    (-3.3165, 0.393, None),
    (6.105, 1.0, 1.6779),  # 10
    (-2.4542, 0.404, 1.6445),
    (2.8644, 1.374, 1.43389),
    (-7.47, 0.342, None),
    (3.8674, 0.678, 1.497),
    (-13.0111, 0.327, None),  # 15
    (2.2337, 0.663, 1.7725),
    (3.5714, 2.186, None),
    (INF, 0.262, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4591243A/embodiment-4")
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

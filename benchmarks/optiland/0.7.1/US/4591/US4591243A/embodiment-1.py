"""US4591243A/embodiment-1: microscope objective, 11 elements, 1 mm, NA 0.5. Optiland 0.7.1.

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
    (-1.216, 0.719, 1.726),  # 1
    (1.6982, 0.745, 1.78472),
    (-1.8617, 0.026, None),
    (-32.062, 0.34, 1.497),
    (-1.6744, 0.183, 1.71736),  # 5
    (3.4885, 1.151, None),
    (-9.1009, 0.492, 1.74),
    (4.13, 1.203, 1.497),
    (-3.4966, 0.392, None),
    (6.1119, 1.02, 1.6779),  # 10
    (-2.41, 0.429, 1.6445),
    (2.7803, 1.396, 1.43389),
    (-7.4367, 0.392, None),
    (3.8062, 0.706, 1.497),
    (-10.9273, 0.052, None),  # 15
    (2.2539, 0.662, 1.7725),
    (3.4982, 2.206, None),
    (INF, 0.262, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4591243A/embodiment-1")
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

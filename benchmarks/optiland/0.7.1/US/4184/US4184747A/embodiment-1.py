"""US4184747A/embodiment-1: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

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
    (-1.1815, 0.1801, 1.61484),  # 1
    (5.3865, 0.8023, 1.72),
    (-1.8502, 3.385, None),
    (2.5774, 0.8296, 1.4925),
    (-1.9211, 0.2182, 1.80741),  # 5
    (35.0845, 0.0537, None),
    (2.0299, 0.9118, 1.4925),
    (-1.9721, 0.2101, 1.57501),
    (-70.2367, 0.0345, None),
    (1.2888, 0.3976, 1.4925),  # 10
    (8.697, 0.0252, None),
    (0.8883, 0.8512, 1.8044),
    (0.482, 0.1374, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4184747A/embodiment-1")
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

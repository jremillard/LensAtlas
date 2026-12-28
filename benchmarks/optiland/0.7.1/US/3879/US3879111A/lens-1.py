"""US3879111A/lens-1: microscope objective, 8 elements, 5.066 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.5858

ROWS = [  # radius, thickness, index
    (-5.803, 0.78, 1.62012),  # 1
    (27.195, 2.29, 1.72),
    (-8.3, 14.54, None),
    (11.865, 4.57, 1.48656),
    (-8.806, 0.88, 1.8044),  # 5
    (121.77, 0.56, None),
    (8.871, 4.33, 1.48656),
    (-9.205, 0.88, 1.57501),
    (-56.4, 0.28, None),
    (6.864, 1.68, 1.48656),  # 10
    (28.341, 0.25, None),
    (3.77, 3.92, 1.7737),
    (2.166, 0.717, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US3879111A/lens-1")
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

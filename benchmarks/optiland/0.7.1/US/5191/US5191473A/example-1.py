"""US5191473A/example-1: microscope objective, 9 elements, 16.75 mm, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15.075

ROWS = [  # radius, thickness, index
    (30.28, 3.63, 1.639),  # 1
    (-54.235, 0.15, None),
    (9.606, 4.95, 1.439),
    (-40.37, 3.0, 1.676),
    (6.281, 4.5, None),  # 5
    (-7.201, 2.84, 1.498),
    (11.334, 5.99, 1.439),
    (-11.227, 2.52, None),
    (23.794, 4.78, 1.439),
    (-17.018, 0.78, None),  # 10
    (13.747, 3.88, 1.439),
    (-912.162, 0.17, None),
    (7.93, 5.14, 1.439),
    (-22.517, 1.76, 1.652),
    (7.35, 3.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5191473A/example-1")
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

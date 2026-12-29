"""US6717739B2/embodiment-3: stereo microscope objective, 8 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 60.0  # printed for the strongest magnification

ROWS = [  # radius, thickness, index
    (255.98, 17.56, 1.52855),  # 1
    (-794.95, 17.86, None),
    (-105.15, 10.67, 1.63775),
    (201.59, 27.12, 1.80518),
    (-457.69, 0.53, None),  # 5
    (487.71, 10.67, 1.63775),
    (126.76, 55.97, 1.52855),
    (-158.41, 0.27, None),
    (183.88, 10.67, 1.80518),
    (83.11, 45.32, 1.52855),  # 10
    (-977.72, 0.27, None),
    (66.82, 51.14, 1.52855),
    (192.62, 42.02414, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6717739B2/embodiment-3")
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

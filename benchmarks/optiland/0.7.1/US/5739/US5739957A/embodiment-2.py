"""US5739957A/embodiment-2: microscope objective, 11 elements, 4.5 mm, NA 1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 12.15

ROWS = [  # radius, thickness, index
    (-13.056, 1.56, 1.50378),  # 1
    (14.515, 4.82, 1.58144),
    (-18.693, 11.2, None),
    (17.072, 1.6, 1.6779),
    (7.781, 6.06, 1.43389),  # 5
    (-15.816, 1.49, 1.59551),
    (111.954, 0.84, None),
    (9.398, 6.7, 1.497),
    (-9.387, 1.09, 1.58144),
    (7.835, 4.1, 1.43875),  # 10
    (-118.406, 0.27, None),
    (5.323, 3.01, 1.497),
    (32.904, 0.1, None),
    (2.379, 2.78, 1.7865),
    (1.437, 0.3, 1.50378),  # 15
    (INF, 0.13, 1.515),
    (INF, 0.17, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5739957A/embodiment-2")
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

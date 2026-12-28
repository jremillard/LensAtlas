"""US5739957A/embodiment-4: microscope objective, 10 elements, 9 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (-22.04, 1.7, 1.50378),  # 1
    (11.796, 5.0, 1.59551),
    (-67.229, 3.27, None),
    (27.168, 1.7, 1.59551),
    (13.357, 7.0, 1.43389),  # 5
    (-10.509, 1.6, 1.6134),
    (-62.596, 1.65, None),
    (15.8, 3.49, 1.497),
    (73.493, 4.05, None),
    (10.035, 4.5, 1.497),  # 10
    (-20.224, 1.5, 1.59551),
    (15.403, 3.49, None),
    (6.033, 2.0, 1.497),
    (27.007, 0.19, None),
    (3.451, 2.9, 1.617),  # 15
    (2.609, 0.85, None),
    (INF, 0.17, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5739957A/embodiment-4")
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

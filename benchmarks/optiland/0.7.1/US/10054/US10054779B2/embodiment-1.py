"""US10054779B2/embodiment-1: microscope objective, 10 elements, 27.979 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 22.3832

ROWS = [  # radius, thickness, index
    (18.171, 2.0, 1.75844),  # 1
    (10.82, 7.0, 1.48794),
    (73.918, 3.3, None),
    (-21.287, 12.52, 1.43985),
    (-11.713, 2.47, 1.71616),  # 5
    (-16.078, 0.1, None),
    (24.234, 2.5, 1.75844),
    (13.82, 10.4, 1.43985),
    (-17.911, 2.02, None),
    (-15.962, 3.2, 1.72539),  # 10
    (-10.984, 2.7, 1.62033),
    (17.277, 0.92, None),
    (22.386, 3.96, 1.59446),
    (-38.68, 1.507, None),
    (10.745, 7.97, 1.88815),  # 15
    (7.717, 5.95601, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10054779B2/embodiment-1")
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

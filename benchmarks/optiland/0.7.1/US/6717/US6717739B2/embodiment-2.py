"""US6717739B2/embodiment-2: stereo microscope objective, 8 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 44.0  # printed for the strongest magnification

ROWS = [  # radius, thickness, index
    (138.32, 14.17, 1.497),  # 1
    (-1150.29, 9.6, None),
    (-106.88, 7.83, 1.61336),
    (135.47, 17.53, 1.80518),
    (-480.42, 10.98, None),  # 5
    (-544.7, 7.83, 1.61336),
    (129.7, 29.22, 1.497),
    (-120.0, 0.2, None),
    (145.9, 7.83, 1.80518),
    (67.35, 27.68, 1.497),  # 10
    (-1012.75, 20.41, None),
    (57.59, 37.6, 1.497),
    (217.52, 42.02375, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6717739B2/embodiment-2")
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

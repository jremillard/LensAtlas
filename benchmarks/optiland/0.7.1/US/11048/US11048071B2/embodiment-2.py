"""US11048071B2/embodiment-2: microscope objective, 9 elements, 18 mm, NA 0.4. Optiland 0.7.1.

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
    (13.7625, 3.5314, 1.43875),  # 1
    (195.0855, 0.2273, None),
    (10.1943, 4.1702, 1.43875),
    (-71.5741, 2.9004, 1.51633),
    (5.2712, 5.7127, None),  # 5
    (-7.2585, 4.4914, 1.51633),
    (9.1271, 4.8105, 1.43875),
    (-12.838, 1.6875, None),
    (18.5105, 4.4917, 1.43875),
    (-14.7711, 0.2048, None),  # 10
    (18.6394, 2.8128, 1.43875),
    (-126.8294, 0.2018, None),
    (10.5622, 3.4815, 1.497),
    (-12.2083, 4.2261, 1.61336),
    (8.3949, 3.714, None),  # 15
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11048071B2/embodiment-2")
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
out["fg1"] = value(build(ROWS[5:15]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:5]).paraxial.f2())
print(json.dumps(out))

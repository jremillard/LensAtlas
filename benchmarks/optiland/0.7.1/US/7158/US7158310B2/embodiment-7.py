"""US7158310B2/embodiment-7: microscope objective, 13 elements, 4.5 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.1

ROWS = [  # radius, thickness, index
    (6.1329, 2.15, 1.738),  # 1
    (8.9051, 2.437, None),
    (INF, 1.0, 1.61336),
    (4.5107, 2.5, None),
    (-6.4412, 1.0, 1.51633),  # 5
    (7.8019, 3.2775, 1.497),
    (-12.118, 0.2546, None),
    (INF, 2.4509, 1.43875),
    (-9.2864, 1.5, 1.61336),
    (-15.5065, 0.445, None),  # 10
    (45.9757, 1.3951, 1.43875),
    (-41.6145, 0.3034, None),
    (11.0503, 5.0836, 1.43875),
    (-9.1509, 1.65, 1.61336),
    (INF, 0.7549, None),  # 15
    (8.7137, 4.926, 1.43875),
    (-9.8202, 1.5, 1.61336),
    (-110.5711, 1.5, None),
    (15.4123, 1.7157, 1.43875),
    (-19.1818, 0.144, None),  # 20
    (3.0451, 3.3854, 1.755),
    (2.4507, 0.4, None),
    (INF, 0.17, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7158310B2/embodiment-7")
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

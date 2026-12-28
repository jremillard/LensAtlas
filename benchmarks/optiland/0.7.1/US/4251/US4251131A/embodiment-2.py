"""US4251131A/embodiment-2: microscope objective, 6 elements, 1 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.6

ROWS = [  # radius, thickness, index
    (2.8432, 0.6322, 1.5119),  # 1
    (-1.5089, 0.2075, 1.6393),
    (65.8761, 1.3442, None),
    (1.1232, 0.6258, 1.497),
    (-1.3688, 0.198, 1.71736),  # 5
    (4.5198, 0.0383, None),
    (1.0386, 0.2235, 1.6935),
    (2.5224, 0.0192, None),
    (0.6146, 0.5524, 1.804),
    (1.0271, 0.12478, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4251131A/embodiment-2")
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

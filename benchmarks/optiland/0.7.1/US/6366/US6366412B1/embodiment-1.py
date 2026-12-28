"""US6366412B1/embodiment-1: camera lens, 6 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (33.25, 5.67, (1.7608, 47.8)),  # 1
    (128.53, 0.73, None),
    (42.84, 6.04, (1.4985, 81.5)),
    (INF, 0.0, None),
    (INF, 1.48, (1.658, 39.7)),  # 5
    (25.04, 12.25, None),
    (INF, 11.28, None),  # 7: stop
    (-16.36, 1.46, (1.658, 39.7)),
    (-148.39, 0.0, None),
    (-148.39, 6.67, (1.4985, 81.5)),  # 10
    (-23.59, 0.34, None),
    (-111.13, 5.52, (1.7992, 45.3)),
    (-34.51, 69.8556, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6366412B1/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))

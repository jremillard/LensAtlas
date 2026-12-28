"""US2601369A/example-1: camera lens, 4 elements, 1 mm, f/2.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.67

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.3509, 0.13, (1.657, 50.8)),  # 1
    (INF, 0.04, None),
    (-0.7752, 0.02, (1.6535, 33.5)),
    (0.3012, 0.01988, None),
    (INF, 0.03012, None),  # 5: stop
    (2.8571, 0.02, (1.7, 41.2)),
    (0.207, 0.143, (1.744, 44.7)),
    (-0.5474, 0.7947, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2601369A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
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

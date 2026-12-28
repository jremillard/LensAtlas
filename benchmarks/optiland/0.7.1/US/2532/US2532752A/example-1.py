"""US2532752A/example-1: camera lens, 6 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.536, 0.081, (1.657, 51.2)),  # 1
    (1.324, 0.002, None),
    (0.324, 0.1, (1.657, 51.2)),
    (1.295, 0.035, (1.649, 33.8)),
    (0.217, 0.1102, None),  # 5
    (INF, 0.1978, None),  # 6: stop
    (-0.272, 0.018, (1.617, 36.6)),
    (1.079, 0.1, (1.657, 51.2)),
    (-0.341, 0.002, None),
    (6.473, 0.064, (1.67, 47.2)),  # 10
    (-0.806, 0.6035, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2532752A/example-1")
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

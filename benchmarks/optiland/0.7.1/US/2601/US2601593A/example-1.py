"""US2601593A/example-1: camera lens, 6 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.2273, 0.06, (1.7, 41.2)),  # 1
    (0.3846, 0.04, (1.7, 30.3)),
    (0.1695, 0.025, None),
    (0.2801, 0.03, (1.61, 57.3)),
    (0.505, 0.026, None),  # 5
    (INF, 0.026, None),  # 6: stop
    (-0.7692, 0.045, (1.61, 57.3)),
    (-0.3663, 0.027, None),
    (-0.1961, 0.035, (1.7, 30.3)),
    (-0.4762, 0.055, (1.7, 41.2)),  # 10
    (-0.2346, 0.8146, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2601593A/example-1")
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

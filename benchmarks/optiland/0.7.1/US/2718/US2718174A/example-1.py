"""US2718174A/example-1: camera lens, 8 elements, 0.95 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.95 / 1.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.8201, 0.12, (1.6713, 47)),  # 1
    (60.83, 0.004, None),
    (0.4244, 0.122, (1.6713, 47)),
    (1.3983, 0.083, (1.5414, 47.1)),
    (-2.1219, 0.026, (1.7572, 27.5)),  # 5
    (0.2829, 0.123, None),
    (INF, 0.057, None),  # 7: stop
    (-0.6576, 0.018, (1.5414, 47.1)),
    (0.5712, 0.1931, (1.6738, 47)),
    (-0.2386, 0.0181, (1.648, 47.8)),  # 10
    (-0.77, 0.004, None),
    (1.241, 0.07, (1.6216, 60.2)),
    (-2.096, 0.4402, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2718174A/example-1")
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

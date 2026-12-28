"""US9323036B2/example-2: microscope objective, 16 elements, 1.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.8 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.9978, 3.126, (1.738, 32.26)),  # 1: stop
    (-12.2963, 1.01, (1.6134, 44.27)),
    (INF, 2.2255, None),
    (-154.6515, 0.8, (1.6134, 44.27)),
    (3.4454, 2.4057, None),  # 5
    (-2.5014, 1.35, (1.63775, 42.41)),
    (6.4368, 4.1228, (1.497, 81.54)),
    (-4.783, 0.2, None),
    (-10.3207, 0.95, (1.6134, 44.27)),
    (8.8933, 4.023, (1.497, 81.54)),  # 10
    (-12.1854, 0.2, None),
    (15.9911, 5.8915, (1.43875, 94.93)),
    (-7.0218, 1.3, (1.63775, 42.41)),
    (-24.0333, 0.55, None),
    (10.6638, 4.2321, (1.43875, 94.93)),  # 15
    (-84.3318, 1.3, (1.673, 38.15)),
    (7.7274, 6.585, (1.43875, 94.93)),
    (-15.1688, 0.5, None),
    (7.7957, 2.395, (1.497, 81.54)),
    (11.736, 0.2, None),  # 20
    (5.6822, 2.9694, (1.883, 40.76)),
    (9.2878, 0.2, None),
    (2.2113, 2.0, (1.883, 40.76)),
    (3, 0.6, (1.788, 47.37)),
    (INF, 0.125, (1.78036, 19.07)),  # 25
    (INF, 0.15, (1.788, 47.37)),
    (INF, -0.0001, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US9323036B2/example-2")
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

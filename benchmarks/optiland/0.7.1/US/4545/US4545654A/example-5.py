"""US4545654A/example-5: telephoto lens, 8 elements, 100 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 100 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (67.602, 4.952, (1.48749, 70.1)),  # 1: stop
    (-140.306, 0.383, None),
    (40.431, 6.138, (1.497, 81.6)),
    (-103.959, 0.554, None),
    (-96.691, 2.423, (1.7432, 49.3)),  # 5
    (31.576, 0.51, None),
    (29.917, 5.462, (1.497, 81.6)),
    (-1171.904, 12.459, None),
    (-60.204, 1.469, (1.8061, 40.9)),
    (136.017, 5.446, None),  # 10
    (-120.408, 1.76, (1.72151, 29.2)),
    (-39.924, 11.883, None),
    (25.068, 1.656, (1.6935, 53.2)),
    (75.232, 6.319, None),
    (29.476, 1.148, (1.65844, 50.9)),  # 15
    (12.495, 30.1772, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4545654A/example-5")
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

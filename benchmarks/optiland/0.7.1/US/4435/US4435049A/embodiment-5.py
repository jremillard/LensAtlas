"""US4435049A/embodiment-5: camera lens, 7 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.6436, 0.0744, (1.617, 62.8)),  # 1
    (3.4873, 0.0011, None),
    (0.4708, 0.0601, (1.497, 81.6)),
    (0.9042, 0.0041, None),
    (0.3847, 0.1171, (1.6425, 58.4)),  # 5
    (0.4385, 0.0393, None),
    (0.7168, 0.0231, (1.7618, 26.5)),
    (0.2326, 0.1414, None),
    (INF, 0.0656, None),  # 9: stop
    (-0.3592, 0.0455, (1.5814, 40.8)),  # 10
    (0.5959, 0.075, (1.72, 42)),
    (-0.538, 0.006, None),
    (1.8088, 0.0582, (1.6968, 55.5)),
    (-1.097, 0.4491, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4435049A/embodiment-5")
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

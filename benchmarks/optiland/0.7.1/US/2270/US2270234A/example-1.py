"""US2270234A/example-1: camera lens, 3 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.4543, 0.2, (1.812, 41.1)),  # 1
    (-5, 0.05, None),
    (-0.9259, 0.061, (1.995, 26.6)),
    (0.4292, 0.08, None),
    (INF, 0.02, None),  # 5: stop
    (1.176, 0.2, (1.812, 41.1)),
    (-0.6254, 0.699, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2270234A/example-1")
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

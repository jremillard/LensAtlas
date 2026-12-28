"""US2532751A/example-1: camera lens, 6 elements, 1 mm, f/2. Optiland 0.7.1.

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
    (0.578, 0.088, (1.617, 55)),  # 1
    (1.896, 0.003, None),
    (0.351, 0.125, (1.611, 57.2)),
    (INF, 0.038, (1.605, 38)),
    (0.216, 0.152, None),  # 5
    (INF, 0.13, None),  # 6: stop
    (-0.272, 0.038, (1.605, 38)),
    (INF, 0.109, (1.62, 60.3)),
    (-0.352, 0.003, None),
    (5.902, 0.069, (1.62, 60.3)),  # 10
    (-0.635, 0.6328, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2532751A/example-1")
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

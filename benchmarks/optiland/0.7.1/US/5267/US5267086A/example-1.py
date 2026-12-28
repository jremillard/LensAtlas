"""US5267086A/example-1: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.631, 11.59, (1.65844, 50.9)),  # 1
    (470.382, 4.7, (1.78472, 25.7)),
    (65.33, 8.048, None),
    (INF, 6.342, None),  # 4: stop
    (422.168, 2.48, (1.72825, 28.5)),  # 5
    (42.969, 4.32, None),
    (63.854, 6.4, (1.8044, 39.6)),
    (-111.716, 4.12, None),
    (1175.955, 2.94, (1.51633, 64.1)),
    (138.504, 58.8127, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5267086A/example-1")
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

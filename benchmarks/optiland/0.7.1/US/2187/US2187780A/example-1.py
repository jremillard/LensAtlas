"""US2187780A/example-1: camera lens, 4 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (75, 33.0, (1.5182, 59)),  # 1
    (-60, 2.0, (1.74, 28.2)),
    (-273.871, 42.328, None),
    (70.808, 30.0, (1.6031, 60.7)),  # 4: stop
    (-77.496, 10.994, None),  # 5
    (-36.592, 2.0, (1.6034, 38)),
    (643.627, 21.2958, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2187780A/example-1")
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

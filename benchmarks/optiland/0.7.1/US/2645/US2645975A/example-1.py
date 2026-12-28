"""US2645975A/example-1: camera lens, 6 elements, 1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.6248, 0.0735, (1.5891, 61.2)),  # 1
    (2.09, 0.0197, None),
    (0.4501, 0.1428, (1.6073, 59.5)),
    (-2.3268, 0.0214, (1.5785, 41.7)),
    (0.2975, 0.07051, None),  # 5
    (INF, 0.07229, None),  # 6: stop
    (-0.2907, 0.0197, (1.5785, 41.7)),
    (0.9054, 0.1025, (1.6031, 60.7)),
    (-0.3952, 0.002, None),
    (3.0986, 0.0642, (1.6228, 56.9)),  # 10
    (-0.7947, 0.7018, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2645975A/example-1")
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

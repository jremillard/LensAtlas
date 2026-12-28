"""US5920436A/example-1: camera lens, 9 elements, 24 mm, f/0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 24 / 0.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (268.23, 3.2, (1.785, 43.7)),  # 1
    (-95.04, 0.3, None),
    (26.75, 4.9, (1.835, 42.7)),
    (103.28, 0.46, None),
    (220.97, 1.25, (1.78472, 25.7)),  # 5
    (41.65, 0.1, None),
    (13.59, 3.25, (1.835, 42.7)),
    (18.12, 1.0, (1.64769, 33.9)),
    (9.29, 4.5, None),
    (INF, 4.5, None),  # 10: stop
    (-11.37, 1.0, (1.84666, 23.9)),
    (53.35, 5.85, (1.883, 40.9)),
    (-17.18, 0.2, None),
    (70.44, 3.55, (1.883, 40.9)),
    (-35.35, 0.1, None),  # 15
    (23.33, 2.9, (1.835, 42.7)),
    (44.83, 10.0, None),
    (INF, 2.65, (1.51633, 64.1)),
    (INF, -1.5752, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5920436A/example-1")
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

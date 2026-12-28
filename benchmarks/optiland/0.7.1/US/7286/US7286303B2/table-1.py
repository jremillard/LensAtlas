"""US7286303B2/table-1: camera lens, 9 elements, 45.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 45.3 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.9956, 1.5, (1.6968, 55.5)),  # 1
    (17.3927, 2.0, None),
    (35.0333, 3.0, (1.7552, 27.5)),
    (70.9037, 1.0, None),
    (20.4157, 3.5, (1.72, 50.3)),  # 5
    (-304.9499, 1.0, None),
    (200, 1.5, (1.62004, 36.3)),
    (16.6496, 4.0, None),
    (INF, 4.0, None),  # 9: stop
    (-14.6537, 2.0, (1.71736, 29.5)),  # 10
    (233.334, 5.0, (1.7725, 49.6)),
    (-20.0075, 0.2, None),
    (257.9798, 3.5, (1.72, 50.3)),
    (-34.8265, 0.669, None),
    (61.6658, 1.0, (1.72, 50.3)),  # 15
    (36.9213, 1.8, None),
    (147.6397, 3.0, (1.54072, 47.2)),
    (-182.6472, 42.6054, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7286303B2/table-1")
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

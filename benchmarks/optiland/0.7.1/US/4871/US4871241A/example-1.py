"""US4871241A/example-1: telephoto lens, 13 elements, 135 mm, f/4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 135 / 4.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.08, 4.59, (1.48749, 70.2)),  # 1
    (1080.03, 0.1, None),
    (85, 2.2, (1.80518, 25.4)),
    (53.5, 0.15, None),
    (55.555, 6.03, (1.497, 81.6)),  # 5
    (-533.185, 20.86, None),
    (-146.228, 1.28, (1.7725, 49.6)),
    (38.421, 2.11, (1.80518, 25.4)),
    (68.597, 2.56, None),
    (-50.31, 1.28, (1.7432, 49.3)),  # 10
    (32.535, 3.86, (1.80518, 25.4)),
    (267.123, 8.92, None),
    (132.321, 3.6, (1.7432, 49.3)),
    (-62.8, 0.1, None),
    (31.787, 7.76, (1.48749, 70.2)),  # 15
    (-35.19, 1.29, (1.80518, 25.4)),
    (152.991, 2.35, None),
    (INF, 14.7, None),  # 18: stop
    (128.547, 3.71, (1.64769, 33.8)),
    (-47.616, 17.29, None),  # 20
    (-23, 1.2, (1.7859, 44.2)),
    (296.503, 3.0, (1.5927, 35.3)),
    (-60.96, 51.8754, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4871241A/example-1")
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

"""US6359739B1/embodiment-5: telephoto lens, 12 elements, 200 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 200 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (114.509, 2.7, (1.80518, 25.4)),  # 1
    (79.018, 3.997, None),
    (134.784, 7.988, (1.497, 81.6)),
    (-170.737, 0.75, None),
    (52.21, 7.976, (1.497, 81.6)),  # 5
    (233.456, 0.2, None),
    (68.399, 2.0, (1.804, 46.6)),
    (36.527, 8.132, (1.48749, 70.2)),
    (155.309, 3.418, None),
    (-1529.582, 1.8, (1.72916, 54.7)),  # 10
    (27.642, 7.228, (1.69895, 30.1)),
    (78.554, 5.794, None),
    (11433.261, 1.85, (1.6968, 55.5)),
    (139.989, 53.409, None),
    (145.763, 9.404, (1.618, 63.4)),  # 15
    (-44.203, 2.0, (1.80518, 25.4)),
    (-69.546, 1.0, None),
    (INF, 38.984, None),  # 18: stop
    (-62.328, 2.0, (1.48749, 70.2)),
    (48.808, 11.428, None),  # 20
    (62.621, 4.661, (1.7725, 49.6)),
    (230.4, 57.2857, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6359739B1/embodiment-5")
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

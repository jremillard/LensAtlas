"""US20100073777A1/embodiment-1: camera lens, 9 elements, 56.36 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 56.36 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.922, 5.5, (1.7725, 49.6)),  # 1
    (328.301, 0.1, None),
    (29.259, 5.16, (1.8061, 40.9)),
    (50.46, 2.66, None),
    (63.688, 1.41, (1.69895, 30.1)),  # 5
    (19.203, 7.49, None),
    (INF, 2.19, None),  # 7: stop
    (-150, 2.0, (1.58144, 40.7)),
    (INF, 5.49, None),
    (-19.31, 1.5, (1.76182, 26.5)),  # 10
    (77.297, 9.43, (1.834, 37.2)),
    (-28.608, 0.1, None),
    (-251.725, 3.24, (1.8061, 40.9)),
    (-64, 0.1, None),
    (104, 3.42, (1.5924, 68.3)),  # 15
    (-197.685, 1.0, None),
    (INF, 3.0, (1.48749, 70.2)),
    (-174.75, 38.7303, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20100073777A1/embodiment-1")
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

"""US4709998A/embodiment-1: telephoto lens, 9 elements, 100 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 100 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.011, 3.92, (1.48749, 70.15)),  # 1
    (728.935, 0.17, None),
    (44.498, 3.98, (1.456, 90.31)),
    (-192.731, 0.91, None),
    (-177.214, 1.65, (1.6727, 32.1)),  # 5
    (84.509, 0.17, None),
    (26.5, 2.67, (1.48749, 70.15)),
    (54.802, 10.17, None),
    (185.681, 1.99, (1.80518, 25.43)),
    (-105.924, 0.97, (1.6125, 44.9)),  # 10
    (16.356, 18.26, None),  # 11: stop
    (32.629, 1.59, (1.51728, 69.56)),
    (86.198, 2.16, None),
    (-162.379, 1.65, (1.66446, 35.71)),
    (-36.411, 0.91, None),  # 15
    (-33.495, 0.97, (1.6779, 50.72)),
    (-206.402, 33.5098, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4709998A/embodiment-1")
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

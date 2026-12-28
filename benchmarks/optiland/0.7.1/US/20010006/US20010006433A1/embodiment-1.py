"""US20010006433A1/embodiment-1: zoom lens, 11 elements, 103 mm, f/4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 103 / 4.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (146.86, 5.672, (1.48749, 70.2)),  # 1
    (-310.301, 0.15, None),
    (83.006, 1.9, (1.80518, 25.4)),
    (56.948, 0.184, None),
    (57.774, 6.301, (1.48749, 70.2)),  # 5
    (219.852, 14.662, None),
    (547.113, 1.4, (1.744, 44.8)),
    (18.043, 5.271, (1.80518, 25.4)),
    (57.829, 2.684, None),
    (-53.299, 1.3, (1.804, 46.6)),  # 10
    (141.758, 21.956, None),
    (INF, 0.75, None),  # 12: stop
    (75.674, 3.777, (1.6516, 58.5)),
    (-75.674, 0.1, None),
    (35.935, 5.354, (1.51633, 64.1)),  # 15
    (-55.726, 1.3, (1.84666, 23.8)),
    (541.889, 42.454, None),
    (65.681, 2.564, (1.80518, 25.4)),
    (-374.379, 3.329, None),
    (-31.064, 1.2, (1.804, 46.6)),  # 20
    (-277.927, 49.7104, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20010006433A1/embodiment-1")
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

"""US4338001A/embodiment-2: telephoto lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.012, 6.389, (1.50032, 81.9)),  # 1
    (-78.244, 1.167, None),
    (-76.698, 2.056, (1.7495, 35)),
    (207.222, 3.5, None),
    (43.208, 5.111, (1.65844, 50.8)),  # 5
    (133.333, 32.28, None),
    (INF, 18.22, None),  # 7: stop
    (-19.722, 1.0, (1.51454, 54.6)),
    (-305.556, 0.278, None),
    (122.222, 2.778, (1.79668, 45.4)),  # 10
    (-90.107, 22.9227, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4338001A/embodiment-2")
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

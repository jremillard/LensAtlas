"""US6115188A/example-1: telephoto lens, 15 elements, 293.58 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 293.58 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (130.154, 16.56, (1.496999, 81.5)),  # 1
    (-352.589, 14.11, None),
    (96.004, 11.02, (1.496999, 81.5)),
    (793.095, 4.07, None),
    (-311.697, 4.0, (1.785896, 44.2)),  # 5
    (127.604, 0.15, None),
    (79.467, 13.88, (1.43387, 95.1)),
    (-483.755, 0.17, None),
    (51.083, 5.9, (1.48749, 70.2)),
    (40.134, 26.71, None),  # 10
    (1686.885, 4.61, (1.805181, 25.4)),
    (-107.66, 2.2, (1.834807, 42.7)),
    (94.265, 40.4, None),
    (INF, 8.51, None),  # 14: stop
    (79.49, 1.8, (1.846658, 23.9)),  # 15
    (35.239, 7.2, (1.719995, 50.2)),
    (-238.114, 0.95, None),
    (129.72, 4.25, (1.846658, 23.9)),
    (-97.425, 1.65, (1.603112, 60.6)),
    (36.658, 5.52, None),  # 20
    (-76.051, 1.6, (1.772499, 49.6)),
    (66.247, 2.82, None),
    (78.646, 9.3, (1.719995, 50.2)),
    (-39.586, 1.8, (1.834, 37.2)),
    (-155.699, 4.0, None),  # 25
    (81.751, 5.5, (1.696797, 55.5)),
    (INF, 8.0, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 59.3221, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6115188A/example-1")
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

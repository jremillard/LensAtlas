"""US5061053A/example-1: camera lens, 10 elements, 72 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 72 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (56.821, 2.5, (1.80518, 25.4)),  # 1
    (39.226, 2.04, None),
    (40.89, 9.35, (1.51633, 64.1)),
    (-194.297, 9.25, None),
    (-73.745, 1.5, (1.6968, 55.5)),  # 5
    (54.282, 2.3, None),
    (-60.886, 1.6, (1.6968, 55.5)),
    (30.057, 3.9, (1.80518, 25.4)),
    (409.381, 22.78, None),
    (INF, 0.9, None),  # 10: stop
    (65.971, 4.46, (1.51633, 64.1)),
    (-65.971, 0.1, None),
    (43.333, 5.51, (1.51633, 64.1)),
    (-43.333, 1.7, (1.80518, 25.4)),
    (-439.612, 33.71, None),  # 15
    (80.409, 4.54, (1.58267, 46.4)),
    (-195.051, 11.78, None),
    (-26.679, 1.7, (1.58913, 61.2)),
    (-80.821, 39.8434, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5061053A/example-1")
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

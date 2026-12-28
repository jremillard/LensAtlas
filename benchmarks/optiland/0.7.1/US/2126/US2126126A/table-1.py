"""US2126126A/table-1: fisheye lens, 4 elements, 100 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 100 / 8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 6.55, (1.62313, 57)),  # 1
    (215.58, 110.28, None),
    (INF, 2.36, None),  # 3: stop
    (-42.7, 6.81, (1.51746, 58.9)),
    (-21.2, 1.31, None),  # 5
    (-16.15, 2.99, (1.55088, 49.6)),
    (100.88, 6.42, (1.60284, 60.6)),
    (-23.08, 157.8809, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2126126A/table-1")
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

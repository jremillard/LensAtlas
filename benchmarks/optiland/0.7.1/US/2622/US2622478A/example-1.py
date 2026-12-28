"""US2622478A/example-1: camera lens, 7 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (52.15, 14.5, (1.69112, 54.8)),  # 1
    (-305.2, 0.4, None),
    (-267.54, 5.3, (1.65017, 33.7)),
    (99.67, 0.2, None),
    (37.18, 6.6, (1.69112, 54.8)),  # 5
    (68.86, 4.4, (1.54814, 45.9)),
    (24.09, 9.9, None),
    (INF, 9.0, None),  # 8: stop
    (-32.36, 3.6, (1.58217, 38)),
    (119.76, 9.3, (1.69112, 54.8)),  # 10
    (-51.45, 2.0, None),
    (275.26, 6.0, (1.69112, 54.8)),
    (-95.62, 56.9082, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2622478A/example-1")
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

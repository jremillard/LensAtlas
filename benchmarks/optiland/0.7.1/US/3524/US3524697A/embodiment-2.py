"""US3524697A/embodiment-2: fisheye lens, 11 elements, 10 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 10 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (204.583, 10.2, (1.5168, 64.2)),  # 1
    (83.879, 43.0, None),
    (112.709, 5.7, (1.61272, 58.6)),
    (38.564, 31.1, None),
    (113.858, 4.9, (1.62041, 60.3)),  # 5
    (18.167, 19.6, None),
    (-84.202, 1.6, (1.48848, 70.3)),
    (21.757, 5.7, (1.7847, 26)),
    (-409.165, 1.6, (1.76764, 46.5)),
    (75.696, 4.1, None),  # 10
    (INF, 2.5, (1.51743, 58.5)),
    (INF, 4.1, None),
    (INF, 4.1, None),  # 13: stop
    (-4091.653, 7.2, (1.78477, 26)),
    (18.822, 14.3, (1.74443, 49.4)),  # 15
    (-71.604, 0.2, None),
    (-388.707, 6.1, (1.76764, 46.5)),
    (-36.825, 21.9, None),
    (81.833, 3.3, (1.78485, 26)),
    (27.209, 22.1, (1.62041, 60.3)),  # 20
    (-83.108, 22.8594, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3524697A/embodiment-2")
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

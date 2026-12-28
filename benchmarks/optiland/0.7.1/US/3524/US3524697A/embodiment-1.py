"""US3524697A/embodiment-1: fisheye lens, 9 elements, 10 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 10 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (88.722, 4.5, (1.61272, 58.6)),  # 1
    (30.356, 24.5, None),
    (89.627, 3.9, (1.62041, 60.3)),
    (14.301, 15.5, None),
    (-66.282, 1.3, (1.48848, 70.3)),  # 5
    (17.127, 5.8, (1.7847, 26)),
    (59.586, 3.2, None),
    (INF, 1.9, (1.51743, 58.5)),
    (INF, 4.0, None),
    (INF, 2.4, None),  # 10: stop
    (-3220.849, 5.6, (1.78477, 26)),
    (14.816, 11.3, (1.74372, 45)),
    (-56.365, 0.2, None),
    (-305.981, 4.8, (1.76764, 46.5)),
    (-28.988, 17.2, None),  # 15
    (64.417, 2.6, (1.78485, 26)),
    (22.224, 17.4, (1.6223, 53.1)),
    (-69.508, 17.8604, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3524697A/embodiment-1")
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

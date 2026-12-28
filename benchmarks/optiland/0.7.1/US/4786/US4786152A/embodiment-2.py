"""US4786152A/embodiment-2: telephoto lens, 8 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.354, 5.665, (1.4931, 83.55)),  # 1: stop
    (-393.742, 0.152, None),
    (40.866, 5.67, (1.5168, 64.2)),
    (73.223, 0.169, None),
    (26.82, 4.091, (1.58913, 61.11)),  # 5
    (84.56, 0.928, None),
    (416.813, 2.681, (1.62588, 35.7)),
    (18.326, 14.168, None),
    (2276.659, 2.108, (1.75, 25.14)),
    (-79.897, 1.546, (1.6405, 60.08)),  # 10
    (48.627, 3.544, None),
    (55.161, 1.035, (1.56732, 42.84)),
    (27.732, 18.134, None),
    (41.398, 4.096, (1.48749, 70.44)),
    (-68.776, 31.4853, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4786152A/embodiment-2")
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

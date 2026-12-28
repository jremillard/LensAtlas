"""US2861500A/example-1: camera lens, 6 elements, 100 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10  # the stop is behind it, no result depends on that
EPD = 100 / 1.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (108.38, 19.2, (1.62056, 60)),  # 1
    (-200.12, 0.115, None),
    (-199.89, 6.6, (1.61999, 36.4)),
    (220.4, 0.666, None),
    (72.02, 16.658, (1.62056, 60)),  # 5
    (108.38, 0.573, None),
    (47.96, 16.658, (1.65833, 51)),
    (108.38, 4.477, None),
    (371.46, 11.14, (1.75524, 27.6)),
    (30.74, 16.658, None),  # 10: stop
    (56.7, 8.901, (1.74414, 45)),
    (-199.89, 36.2824, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2861500A/example-1")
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

"""US2771006A/example-1: camera lens, 6 elements, 100 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 1.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (93.32, 11.32, (1.7169, 47.8)),  # 1
    (358.32, 0.4, None),
    (46.32, 20.0, (1.6444, 47.9)),
    (INF, 2.0, (1.5892, 41)),
    (28.68, 14.0, None),  # 5
    (INF, 10.0, None),  # 6: stop
    (-41.32, 6.0, (1.7618, 26.5)),
    (60.8, 22.0, (1.7449, 44.7)),
    (-55, 13.0, None),
    (90.2, 16.0, (1.7169, 47.8)),  # 10
    (-212.6, 56.1185, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2771006A/example-1")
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

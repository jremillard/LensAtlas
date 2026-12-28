"""US2259004A/example-1: camera lens, 7 elements, 100 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.3, 12.77, (1.618, 53.8)),  # 1
    (425.8, 0.56, None),
    (58.8, 5.62, (1.568, 42.7)),
    (33.7, 15.38, (1.637, 55.7)),
    (151.3, 5.17, None),  # 5
    (-303.7, 3.37, (1.672, 32.2)),
    (32.8, 7.61, None),
    (INF, 7.0, None),  # 8: stop
    (118, 18.36, (1.637, 55.7)),
    (-30.6, 3.37, (1.522, 50.7)),  # 10
    (67.4, 11.23, (1.671, 47)),
    (-125.9, 46.9971, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2259004A/example-1")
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

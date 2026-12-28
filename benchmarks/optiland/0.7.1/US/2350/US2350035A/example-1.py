"""US2350035A/example-1: camera lens, 7 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (88.9, 12.5, (1.698, 56.1)),  # 1
    (458, 0.8, None),
    (39.1, 14.7, (1.639, 55.5)),
    (97, 2.9, (1.621, 36.2)),
    (26.9, 12.9, None),  # 5
    (INF, 8.0, None),  # 6: stop
    (-40.7, 7.0, (1.689, 30.9)),
    (-382.8, 18.4, (1.698, 56.1)),
    (-51.5, 0.4, None),
    (98.5, 14.9, (1.744, 45.8)),  # 10
    (-74.3, 4.3, (1.649, 33.8)),
    (INF, 55.3792, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2350035A/example-1")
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

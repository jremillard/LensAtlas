"""US2186622A/example-1: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (52.4, 4.25, (1.6203, 60.3)),  # 1
    (115.16, 0.21, None),
    (27.57, 11.25, (1.6883, 31.2)),
    (-97.07, 1.59, (1.762, 26.5)),
    (21.23, 9.76, None),  # 5
    (-127.46, 2.12, (1.5112, 50.8)),  # 6: stop
    (35.04, 14.33, (1.6664, 48.6)),
    (-73.21, 65.4133, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2186622A/example-1")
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

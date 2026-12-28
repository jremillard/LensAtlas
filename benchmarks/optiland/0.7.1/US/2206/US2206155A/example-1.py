"""US2206155A/example-1: microscope objective, 7 elements, 5.04 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.04 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.3, 3.6, (1.5163, 64)),  # 1: stop
    (-5.4, 0.7, None),
    (9.7, 3.0, (1.516, 56.8)),
    (-5.9, 1.0, (1.6477, 33.9)),
    (40, 10.9, None),  # 5
    (7.2, 1.8, (1.4645, 65.7)),
    (-16.3, 1.05, (1.7174, 29.5)),
    (-695, 0.2, None),
    (4, 1.1, (1.5163, 64)),
    (17.6, 0.05, None),  # 10
    (2.11, 1.5, (1.5264, 60.1)),
    (1.86, 1.3823, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2206155A/example-1")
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

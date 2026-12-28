"""US2724992A/example-1: camera lens, 4 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2  # the stop is behind it, no result depends on that
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.3, 7.5, (1.6909, 54.8)),  # 1
    (305, 8.6, None),  # 2: stop
    (-83.8, 1.6, (1.64611, 34)),
    (33.5, 8.9, None),
    (316, 1.4, (1.60323, 42.5)),  # 5
    (37.2, 10.0, (1.717, 47.9)),
    (-56.225, 80.9011, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2724992A/example-1")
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

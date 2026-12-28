"""US3830559A/example-1: camera lens, 10 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (171.815, 20.41, (1.757, 47.9)),  # 1
    (529.953, 0.82, None),
    (206.162, 7.35, (1.62, 60.3)),
    (73.791, 8.16, None),
    (119.366, 6.12, (1.62, 60.3)),  # 5
    (54.314, 11.84, None),
    (91.723, 6.12, (1.67, 57.3)),
    (60.836, 14.29, None),
    (96.534, 6.12, (1.773, 49.6)),
    (56.518, 46.94, (1.596, 39.2)),  # 10
    (-237.28, 3.75, None),
    (INF, 6.05, None),  # 12: stop
    (-442.731, 42.86, (1.773, 49.6)),
    (-51.983, 6.53, (1.689, 31.1)),
    (229.59, 9.18, None),  # 15
    (-283.402, 11.22, (1.697, 55.6)),
    (-88.571, 0.82, None),
    (374.903, 15.51, (1.697, 55.6)),
    (-229.223, 156.2642, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3830559A/example-1")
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

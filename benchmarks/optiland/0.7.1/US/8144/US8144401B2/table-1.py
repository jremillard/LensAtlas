"""US8144401B2/table-1: projection lens, 13 elements, 20.62 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21
EPD = 20.62 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (166.18, 5.22, (1.73, 54.7)),  # 1
    (INF, 0.15, None),
    (52.76, 2.66, (1.49, 70.2)),
    (25.73, 10.53, None),
    (-444.49, 1.93, (1.85, 23.8)),  # 5
    (33.82, 18.59, None),
    (-154.43, 2.42, (1.49, 70.2)),
    (40.62, 4.81, None),
    (56.04, 7.51, (1.81, 25.4)),
    (-86.23, 21.81, None),  # 10
    (45.04, 4.32, (1.71, 53.9)),
    (-291.19, 0.16, None),
    (19.68, 4.15, (1.77, 49.6)),
    (24.23, 3.41, None),
    (164.61, 1.61, (1.72, 29.5)),  # 15
    (23.25, 2.47, None),
    (37.68, 1.67, (1.85, 23.8)),
    (14.88, 5.7, (1.5, 81.5)),
    (-19.28, 2.68, (1.72, 29.5)),
    (-45.35, 0.24, None),  # 20
    (INF, 0.24, None),  # 21: stop
    (29.47, 3.33, (1.77, 49.6)),
    (29.91, 2.36, None),
    (INF, 2.3, (1.85, 23.8)),
    (-44.77, 28.4063, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8144401B2/table-1")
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

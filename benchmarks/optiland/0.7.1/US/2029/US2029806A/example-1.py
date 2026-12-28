"""US2029806A/example-1: telephoto lens, 6 elements, 100 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (90.64, 11.7, (1.6202, 60.2)),  # 1
    (493.61, 1.1, None),
    (54.11, 13.8, (1.6702, 47.3)),
    (127.66, 11.7, (1.5028, 60.6)),
    (-176.6, 4.2, (1.72, 29.5)),  # 5
    (35.74, 11.3, None),
    (INF, 11.4, None),  # 7: stop
    (84.19, 9.4, (1.6396, 48.3)),
    (-46.15, 31.9, (1.54, 59.6)),
    (-108.81, 36.6701, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2029806A/example-1")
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

"""US2600610A/example-1: camera lens, 7 elements, 100 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (74.44, 9.5, (1.693, 43)),  # 1
    (443.4, 0.3, None),
    (36.99, 11.9, (1.6929, 52.4)),
    (78.85, 7.75, (1.4875, 70)),
    (-804.6, 1.8, (1.7229, 28.5)),  # 5
    (24.06, 10.9, None),
    (INF, 4.0, None),  # 7: stop
    (INF, 4.8, (1.5112, 50.9)),
    (57.47, 19.5, (1.6666, 48.4)),
    (-22.41, 5.0, (1.6072, 56.7)),  # 10
    (-102.8, 43.6978, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2600610A/example-1")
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

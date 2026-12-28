"""US2818776A/example-1: camera lens, 5 elements, 100 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.8, 6.33, (1.67, 47.2)),  # 1
    (136.38, 1.0, None),
    (41.76, 11.14, (1.657, 50.9)),
    (-226, 3.16, (1.668, 32.3)),
    (24.95, 9.3, None),  # 5
    (INF, 7.52, None),  # 6: stop
    (-25.27, 9.26, (1.649, 33.8)),
    (-35.89, 0.08, None),
    (985.84, 8.11, (1.62, 60.3)),
    (-52.05, 70.0098, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2818776A/example-1")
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
